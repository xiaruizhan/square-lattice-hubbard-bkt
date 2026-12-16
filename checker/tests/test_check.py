import csv
import json
import tempfile
import unittest
from pathlib import Path

from checker.check import CheckError, check_submission, exact_2x2_open_reference


SIZES = (10, 12, 16, 20)
T_CRIT = 0.05
DELTA = 0.125
T_PRIME = 0.0


def write_csv(path, fieldnames, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def make_submission(directory: Path, *, pair_sizes=SIZES, twist_pairs=(0.05, 0.10), zero_orders=False):
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "answer.json").write_text(json.dumps({
        "model": {
            "lattice": "square",
            "interaction": "repulsive single-band Hubbard",
            "U_over_t": 8,
            "tprime_range_over_t": [-0.25, 0.25],
            "hole_doping_range": [0.05, 0.25],
            "ensemble": "canonical",
            "boundary_condition": "periodic torus",
        },
        "claim_scope": "positive_witness",
        "Tmax_interval_over_t": [0.05, 0.08],
        "positive_region": {
            "tprime_interval_over_t": [-0.05, 0.05],
            "hole_doping_interval": [0.10, 0.15],
        },
        "finite_size_extrapolation": {"method": "joint scaling analysis"},
    }), encoding="utf-8")
    (directory / "provenance.json").write_text(json.dumps({
        "methods": [
            {
                "name": "DMRG",
                "code_url": "https://example.org/dmrg",
                "commit": "a" * 40,
                "run_command": "python run_dmrg.py",
                "overlap_key": "tp0-delta0.125-T0.05",
            },
            {
                "name": "AFQMC",
                "code_url": "https://example.org/afqmc",
                "commit": "b" * 40,
                "run_command": "python run_afqmc.py",
                "overlap_key": "tp0-delta0.125-T0.05",
            },
        ],
        "uncertainty_method": "independent-seed bootstrap",
        "independent_replicates": 2,
    }), encoding="utf-8")

    energy, double_occ = exact_2x2_open_reference()
    write_csv(directory / "small_cluster.csv", [
        "cluster", "U_over_t", "tprime_over_t", "N_up", "N_down",
        "energy_total_over_t", "double_occ_per_site",
    ], [{
        "cluster": "2x2-open", "U_over_t": 8, "tprime_over_t": 0,
        "N_up": 2, "N_down": 2, "energy_total_over_t": energy,
        "double_occ_per_site": double_occ,
    }])

    finite = []
    pair = []
    orders = []
    for tprime in (-0.025, 0.025):
        for delta in (0.10, 0.15):
            for length in SIZES:
                ns = length * length
                electrons = round((1.0 - delta) * ns)
                n_up = n_down = electrons // 2
                density = (n_up + n_down) / ns
                rho_s = 2.0 * T_CRIT / 3.141592653589793
                for twist in (0.0,) + tuple(v for theta in twist_pairs for v in (theta, -theta)):
                    free_energy = -0.8 * ns + 0.5 * rho_s * twist * twist
                    finite.append({
                        "tprime_over_t": tprime, "delta": delta, "T_over_t": T_CRIT,
                        "Lx": length, "Ly": length, "N_up": n_up, "N_down": n_down,
                        "pair_twist_rad": twist, "F_total_over_t": free_energy,
                        "energy_per_site_over_t": -0.8, "density": density,
                        "double_occ_per_site": 0.04, "sigma_F_over_t": 0.0,
                    })
                if length in pair_sizes:
                    for r in (2.0, 3.0, 4.0, 5.0):
                        amplitude = r ** -0.25
                        pair.append({
                            "tprime_over_t": tprime, "delta": delta, "T_over_t": T_CRIT,
                            "Lx": length, "Ly": length, "r_over_a": r,
                            "Pd_real": amplitude, "Pd_imag": 0.0, "sigma_abs": 0.001 * amplitude,
                        })
                for channel, q_values in (("charge", (0.0, 0.25, 0.5, 1.0)), ("spin", (0.0, 0.25, 0.5, 1.0))):
                    for q in q_values:
                        orders.append({
                            "tprime_over_t": tprime, "delta": delta, "T_over_t": T_CRIT,
                            "Lx": length, "Ly": length, "channel": channel,
                            "qx_over_pi": q, "qy_over_pi": 0.0,
                            "S_q_per_site": 0.0 if zero_orders else (0.1 + q),
                        })
    write_csv(directory / "finite_size.csv", list(finite[0]), finite)
    write_csv(directory / "pair_correlations.csv", list(pair[0]), pair)
    write_csv(directory / "competing_orders.csv", list(orders[0]), orders)


class CheckerTests(unittest.TestCase):
    def test_frozen_open_cluster_reference(self):
        energy, double_occ = exact_2x2_open_reference()
        self.assertAlmostEqual(energy, -1.32023495827193, places=10)
        self.assertAlmostEqual(double_occ, 0.0324979729075, places=10)

    def test_wrong_small_cluster_reference_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary) / "submission"
            make_submission(directory)
            path = directory / "small_cluster.csv"
            with path.open(newline="", encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))
            rows[0]["energy_total_over_t"] = str(float(rows[0]["energy_total_over_t"]) + 1.0)
            write_csv(path, list(rows[0]), rows)
            with self.assertRaisesRegex(CheckError, "small-cluster energy mismatch"):
                check_submission(directory)

    def test_canonical_sector_cannot_change_across_twists(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary) / "submission"
            make_submission(directory)
            path = directory / "finite_size.csv"
            with path.open(newline="", encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))
                fields = list(rows[0])
            row = next(row for row in rows if row["pair_twist_rad"] != "0.0")
            total = int(row["N_up"]) + int(row["N_down"])
            row["N_up"] = str(int(row["N_up"]) + 1)
            row["N_down"] = str(total - int(row["N_up"]))
            write_csv(path, fields, rows)
            with self.assertRaisesRegex(CheckError, "changes canonical particle counts"):
                check_submission(directory)

    def test_joint_diagnostics_require_same_parameter_temperature_and_size(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary) / "submission"
            make_submission(directory, pair_sizes=(10,))
            result = check_submission(directory)
            self.assertEqual(result["same_size_joint_bkt_diagnostic_groups"], 4)
            self.assertEqual(result["same_parameter_temperature_joint_size_count_max"], 1)
            self.assertEqual(result["positive_region_qualifying_parameter_points"], 0)
            self.assertEqual(result["package_status"], "partial-package")

    def test_multi_size_joint_raw_package_passes_structure_checks(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary) / "submission"
            make_submission(directory)
            result = check_submission(directory)
            self.assertEqual(result["same_size_joint_bkt_diagnostic_groups"], 16)
            self.assertEqual(result["same_parameter_temperature_joint_size_count_max"], 4)
            self.assertEqual(result["package_status"], "raw-evidence-package-pass")
            self.assertFalse(result["physics_claim_verified"])

    def test_two_twist_magnitudes_are_required_for_stiffness(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary) / "submission"
            make_submission(directory, twist_pairs=(0.05,))
            result = check_submission(directory)
            self.assertEqual(result["same_size_joint_bkt_diagnostic_groups"], 0)
            self.assertEqual(result["package_status"], "partial-package")

    def test_uniform_upper_bound_must_cover_the_whole_box(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary) / "submission"
            make_submission(directory)
            answer_path = directory / "answer.json"
            answer = json.loads(answer_path.read_text(encoding="utf-8"))
            answer["claim_scope"] = "uniform_upper_bound"
            answer["Tmax_interval_over_t"] = [0.0, 0.04]
            answer["covered_parameter_box"] = {
                "tprime_range_over_t": [-0.2, 0.2],
                "hole_doping_range": [0.05, 0.25],
            }
            answer_path.write_text(json.dumps(answer), encoding="utf-8")
            with self.assertRaisesRegex(CheckError, "whole frozen parameter box"):
                check_submission(directory)

    def test_zero_competing_order_channels_do_not_complete_package(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary) / "submission"
            make_submission(directory, zero_orders=True)
            result = check_submission(directory)
            self.assertEqual(result["competing_order_groups_at_joint_points"], 0)
            self.assertEqual(result["package_status"], "partial-package")


if __name__ == "__main__":
    unittest.main()
