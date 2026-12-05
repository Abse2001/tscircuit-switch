"""Conditional power/energy arithmetic, with unknown loads propagated explicitly.

No load figure below is a measured whole-carrier requirement. LDO input current
is output current plus quiescent current; buck input uses power and efficiency.
"""
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'evidence/power/system-budget'


@dataclass(frozen=True)
class Sum:
    known_W: float
    unknown: frozenset[str] = frozenset()

    def __add__(self, other):
        if self.unknown & other.unknown:
            raise ValueError('A missing load was counted twice')
        return Sum(self.known_W + other.known_W, self.unknown | other.unknown)

    def upstream(self, efficiency):
        if not 0 < efficiency <= 1:
            raise ValueError('Efficiency must be >0 and <=1')
        return Sum(self.known_W / efficiency, self.unknown)

    def as_json(self):
        return {'known_partial_W': self.known_W, 'unknown_loads': sorted(self.unknown),
                'complete_total_W': None if self.unknown else self.known_W}


def buck_input(vout, iout, efficiency, vin, iq):
    return vout * iout / (efficiency * vin) + iq


def ldo_input(iout, iq):
    return iout + iq


def contact_sharing(total_A, resistance_ohm):
    assert all(r > 0 for r in resistance_ohm)
    conductance = [1/r for r in resistance_ohm]
    return [total_A*g/sum(conductance) for g in conductance]


def self_check():
    # A 3.3V 100mA LDO output fed from 5V requires 100mA, not 66mA.
    assert abs(ldo_input(.1, .001)-.101) < 1e-12
    assert abs(buck_input(3.3, .1, .9, 5, .001)-(.33/4.5+.001)) < 1e-12
    missing = Sum(2, frozenset({'display'}))
    assert missing.upstream(.8).as_json()['complete_total_W'] is None
    assert (Sum(1)+missing).known_W == 3
    try:
        missing + missing
    except ValueError:
        pass
    else:
        raise AssertionError('Duplicate unknown leaf was accepted')
    assert abs(sum(contact_sharing(1.8, [.03]+[.09]*5))-1.8) < 1e-12


def main():
    self_check()
    carrier = ROOT/'dist/hub-control-escape/circuit.json'
    carrier_sha = hashlib.sha256(carrier.read_bytes()).hexdigest()
    assert carrier_sha == 'e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19'
    cm4 = ROOT/'evidence/cm4/cm4-datasheet.pdf'
    assert hashlib.sha256(cm4.read_bytes()).hexdigest() == 'd6946f8bb3e0276defa95b99b9d402a01a4805d3de02d53f835e93044ea7af97'
    panel = ROOT/'evidence/display/ER-TFT070-6_Datasheet.pdf'
    assert hashlib.sha256(panel.read_bytes()).hexdigest() == '21ce7d782821a9a4c8ce7afb1136ed0cb56bf5e8ff7268b86b4a1a3bf797f9be'
    sd = json.loads((ROOT/'evidence/module-qualification/gpio-supply-screen.json').read_text())
    sd_limit_A = sd['SD_limit_conditional_screen']['estimated_limit_max_mA']/1000
    # Internal regulators are hypothetical 90% here; no efficiency guarantee.
    # Missing mode-specific consumers are leaves, rather than converter capacities.
    missing = frozenset({
        'module_3v3_U50_GPIO_pullups_and_SD_actual_load',
        'module_1v8_external_actual_load',
        'SYS5V_hub_and_USB_radio_ports',
        'SYS5V_controller_and_haptics',
        'SYS5V_audio_codec_headphone_and_speakers',
        'NVMe_actual_device_and_regulator',
        'RGB_bridge_and_panel_bias',
        'LED_backlight_driver_and_brightness',
        'AON_MCU_PD_charger_and_regulator_losses',
        'module_profile_peaks_boot_and_inrush'})
    mode_budgets = []
    for module in ['CM4', 'RK3566']:
        for mode in ['boot', 'idle', 'gaming', 'charging_while_running', 'suspend']:
            # Do not re-label the CM4 typical operating value as a gaming peak.
            m = missing | frozenset({f'{module}_{mode}_base_current'})
            mode_budgets.append({'module': module, 'mode': mode,
                                 **Sum(0, m).as_json(), 'accepted': False})
    module_scenarios = []
    for sd_A in [0, .4, sd_limit_A]:
        external_5V_A = buck_input(3.3, sd_A, .9, 5, 0)
        current = 1.4 + external_5V_A
        module_scenarios.append({'kind': 'CM4_typical_operating_plus_hypothetical_SD',
            'base_5V_A': 1.4, 'hypothetical_SD_3v3_A': sd_A,
            'SD_value_is_expected_draw': False,
            'assumed_internal_conversion_efficiency': .9,
            'additional_5V_A': external_5V_A, 'partial_module_5V_A': current,
            'ideal_six_contact_average_A': current/6,
            'below_nominal_balanced_1p8A_sum': current <= 1.8,
            'complete_module_load_or_contact_acceptance': False})
    energy = []
    for module_A, kind in [(.4, 'CM4_datasheet_typical_idle'), (1.4, 'CM4_datasheet_typical_operating')]:
        for auxiliary_W in [0, 2, 4, 6]:
            load_W = 5*module_A + auxiliary_W
            runtime = 3.7*10*.9/load_W
            energy.append({'module_case': kind, 'module_5V_A': module_A,
                'hypothetical_extra_output_load_W': auxiliary_W,
                'output_load_W': load_W, 'assumed_pack_voltage_V': 3.7,
                'assumed_pack_capacity_Ah': 10, 'assumed_energy_efficiency': .9,
                'conditional_runtime_h': runtime,
                'conditional_capacity_Ah_for_6h': load_W*6/(3.7*.9),
                'conditional_capacity_Ah_for_8h': load_W*8/(3.7*.9),
                'not_measured_runtime_or_capacity_requirement': True})
    output = {'status': 'INCOMPLETE_BUDGET_WITH_CONDITIONAL_SENSITIVITY',
        'carrier_sha256': carrier_sha, 'mode_budgets': mode_budgets,
        'CM4_partial_module_scenarios': module_scenarios,
        'energy_scenarios': energy,
        'selected_panel_source_screen': {
            'model': 'ER-TFT070-6', 'datasheet_page': 10,
            'page_visually_inspected': True,
            'backlight_topology': '3 LEDs series, 9 groups parallel',
            'backlight_typical_total_A': .135,
            'backlight_max_total_A': .180,
            'backlight_forward_V_at_180mA': {'min': 9., 'typ': 9.6, 'max': 10.2},
            'backlight_table_endpoint_W': .180*10.2,
            'DVDD_normal_typical_A': .015, 'DVDD_normal_max_A': .025,
            'DVDD_normal_max_V': 3.6, 'DVDD_table_endpoint_W': .025*3.6,
            'AVDD_VGH_VGL_current_bounds_A': None,
            'touch_and_RGB_bridge_current_bounds_A': None,
            'complete_display_input_power_W': None,
            'conditional_endpoint_input_W_with_LED_eff_85pct_DVDD_eff_90pct':
                .180*10.2/.85 + .025*3.6/.9,
            'efficiencies_and_simultaneous_full_system_corner_qualified': False,
            'LED_K_must_not_be_silently_grounded_for_current_sink_design': True,
            'VCOM_min_typ_conflict_unresolved': True},
        'illustrative_current_sharing': {
            'assumed_contact_resistances_ohm': [.03]+[.09]*5,
            'currents_A_at_hypothetical_total_1p8A': contact_sharing(1.8, [.03]+[.09]*5),
            'resistance_values_are_guaranteed_distribution': False,
            'purpose': 'Show why multiplying six contact ratings is not a sharing proof'},
        'capacity_ratings_used_as_expected_load': False,
        'unknown_loads_treated_as_zero': False,
        'carrier_changed': False, 'pack_selected': False, 'order_ready': False}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT/'budget.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({'mode_budgets': len(mode_budgets),
        'all_mode_totals_unknown': all(x['complete_total_W'] is None for x in mode_budgets),
        'CM4_partial_scenarios_A': [x['partial_module_5V_A'] for x in module_scenarios],
        'ten_Ah_CM4_typical_operating_only_conditional_h': energy[4]['conditional_runtime_h'],
        'self_checks': 'passed'}, indent=2))


if __name__ == '__main__':
    main()
