#!/usr/bin/env python3
"""Structural and arithmetic checker for Hubbard-model evidence packages.

This program checks provenance fields, raw-data shape, a frozen exact-diagonalization
reference, twist-curvature arithmetic, and same-size BKT diagnostics. It does not
verify a thermodynamic-limit claim, a phase diagram, or a uniform upper bound.
"""

from __future__ import annotations

import csv
import itertools
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path


TP_RANGE = (-0.25, 0.25)
DELTA_RANGE = (0.05, 0.25)
SMALL_CLUSTER_TOL = 1e-6


class CheckError(Exception):
    """A malformed, inconsistent, or incomplete submission package."""


def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CheckError(f"cannot read {path.name}: {exc}") from exc


def read_csv(path: Path, required):
    try:
        with path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames is None:
                raise CheckError(f"{path.name}: missing header")
            missing = sorted(set(required) - set(reader.fieldnames))
            if missing:
                raise CheckError(f"{path.name}: missing columns {', '.join(missing)}")
            rows = list(reader)
    except OSError as exc:
        raise CheckError(f"cannot read {path.name}: {exc}") from exc
    if not rows:
        raise CheckError(f"{path.name}: no data rows")
    return rows


def number(row, key, filename):
    try:
        value = float(row[key])
    except (TypeError, ValueError, KeyError) as exc:
        raise CheckError(f"{filename}: {key} must be numeric") from exc
    if not math.isfinite(value):
        raise CheckError(f"{filename}: {key} must be finite")
    return value


def json_number(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise CheckError(f"{name} must be a finite number")
    return float(value)


def coordinate(value):
    return round(float(value), 8)


def bit_count_between(mask, left, right):
    lo, hi = sorted((left, right))
    width = hi - lo - 1
    if width <= 0:
        return 0
    return (mask >> (lo + 1) & ((1 << width) - 1)).bit_count()


def hop(mask, destination, source):
    """Return (new occupation mask, fermion sign), or None if blocked."""
    if not (mask >> source) & 1 or (mask >> destination) & 1:
        return None
    sign = -1 if bit_count_between(mask, destination, source) % 2 else 1
    return mask ^ (1 << destination) ^ (1 << source), sign


def jacobi_ground_state(matrix, tolerance=1e-12):
    """Diagonalize a small real symmetric matrix with Jacobi rotations."""
    n = len(matrix)
    a = [row[:] for row in matrix]
    vectors = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for _ in range(100):
        largest = 0.0
        for p in range(n - 1):
            for q in range(p + 1, n):
                apq = a[p][q]
                largest = max(largest, abs(apq))
                if abs(apq) <= tolerance:
                    continue
                tau = (a[q][q] - a[p][p]) / (2.0 * apq)
                tangent = 1.0 if tau == 0.0 else math.copysign(1.0, tau) / (
                    abs(tau) + math.sqrt(1.0 + tau * tau)
                )
                cosine = 1.0 / math.sqrt(1.0 + tangent * tangent)
                sine = tangent * cosine
                app, aqq = a[p][p], a[q][q]
                a[p][p] = app - tangent * apq
                a[q][q] = aqq + tangent * apq
                a[p][q] = a[q][p] = 0.0
                for k in range(n):
                    if k != p and k != q:
                        akp, akq = a[k][p], a[k][q]
                        a[k][p] = a[p][k] = cosine * akp - sine * akq
                        a[k][q] = a[q][k] = sine * akp + cosine * akq
                    vkp, vkq = vectors[k][p], vectors[k][q]
                    vectors[k][p] = cosine * vkp - sine * vkq
                    vectors[k][q] = sine * vkp + cosine * vkq
        if largest <= tolerance:
            break
    else:
        raise CheckError("internal exact diagonalization did not converge")
    index = min(range(n), key=lambda i: a[i][i])
    return a[index][index], [vectors[k][index] for k in range(n)]


def exact_2x2_open_reference():
    """Ground energy and double occupancy/site at U/t=8, N_up=N_down=2."""
    sites = 4
    sector = list(itertools.combinations(range(sites), 2))
    masks = [sum(1 << i for i in occ) for occ in sector]
    states = [(up, down) for up in masks for down in masks]
    index = {state: i for i, state in enumerate(states)}
    matrix = [[0.0] * len(states) for _ in states]
    edges = [(0, 1), (2, 3), (0, 2), (1, 3)]
    for col, (up, down) in enumerate(states):
        matrix[col][col] += 8.0 * (up & down).bit_count()
        for mask, spin in ((up, 0), (down, 1)):
            for left, right in edges:
                for destination, source in ((left, right), (right, left)):
                    moved = hop(mask, destination, source)
                    if moved is None:
                        continue
                    new_mask, sign = moved
                    new_state = (new_mask, down) if spin == 0 else (up, new_mask)
                    matrix[index[new_state]][col] += -sign
    energy, vector = jacobi_ground_state(matrix)
    double_occ = sum(
        probability * (up & down).bit_count() / sites
        for probability, (up, down) in zip((x * x for x in vector), states)
    )
    return energy, double_occ


def validate_small_cluster(directory: Path):
    rows = read_csv(directory / "small_cluster.csv", {
        "cluster", "U_over_t", "tprime_over_t", "N_up", "N_down",
        "energy_total_over_t", "double_occ_per_site",
    })
    if len(rows) != 1:
        raise CheckError("small_cluster.csv must contain exactly one reference row")
    row = rows[0]
    if row["cluster"] != "2x2-open":
        raise CheckError("small_cluster.csv: cluster must be 2x2-open")
    expected = {"U_over_t": 8.0, "tprime_over_t": 0.0, "N_up": 2.0, "N_down": 2.0}
    for key, value in expected.items():
        if number(row, key, "small_cluster.csv") != value:
            raise CheckError(f"small_cluster.csv: {key} does not match the frozen test")
    energy, double_occ = exact_2x2_open_reference()
    submitted_energy = number(row, "energy_total_over_t", "small_cluster.csv")
    submitted_double = number(row, "double_occ_per_site", "small_cluster.csv")
    if abs(submitted_energy - energy) > SMALL_CLUSTER_TOL:
        raise CheckError(f"small-cluster energy mismatch: expected {energy:.10f}")
    if abs(submitted_double - double_occ) > SMALL_CLUSTER_TOL:
        raise CheckError(f"small-cluster double occupancy mismatch: expected {double_occ:.10f}")
    return {"energy_total_over_t": energy, "double_occ_per_site": double_occ}


def fit_power_law(rows):
    """Fit |P_d(r)|=A r^-eta with inverse-variance weights in log space."""
    points = []
    for row in rows:
        r = number(row, "r_over_a", "pair_correlations.csv")
        re = number(row, "Pd_real", "pair_correlations.csv")
        im = number(row, "Pd_imag", "pair_correlations.csv")
        sigma = number(row, "sigma_abs", "pair_correlations.csv")
        amplitude = math.hypot(re, im)
        if sigma < 0:
            raise CheckError("pair_correlations.csv: sigma_abs must be nonnegative")
        if r >= 2 and amplitude > max(1e-14, 2.0 * sigma):
            log_sigma = max(sigma / amplitude, 0.05)
            points.append((math.log(r), math.log(amplitude), 1.0 / (log_sigma * log_sigma)))
    if len(points) < 4:
        return None
    weight_sum = sum(weight for _, _, weight in points)
    xbar = sum(weight * x for x, _, weight in points) / weight_sum
    ybar = sum(weight * y for _, y, weight in points) / weight_sum
    sxx = sum(weight * (x - xbar) ** 2 for x, _, weight in points)
    if sxx <= 0:
        return None
    slope = sum(weight * (x - xbar) * (y - ybar) for x, y, weight in points) / sxx
    intercept = ybar - slope * xbar
    residual = sum(weight * (y - intercept - slope * x) ** 2 for x, y, weight in points)
    total = sum(weight * (y - ybar) ** 2 for _, y, weight in points)
    r_squared = 1.0 if total == 0 and residual == 0 else (0.0 if total == 0 else 1.0 - residual / total)
    return {"eta_d": -slope, "sigma_eta_d": math.sqrt(1.0 / sxx), "r_squared": r_squared, "points": len(points)}


def parse_model(answer):
    model = answer.get("model")
    if not isinstance(model, dict):
        raise CheckError("answer.json: model must be an object")
    if model.get("lattice") != "square" or model.get("interaction") != "repulsive single-band Hubbard":
        raise CheckError("answer.json: model must be the repulsive single-band square-lattice Hubbard model")
    if json_number(model.get("U_over_t"), "model.U_over_t") != 8.0:
        raise CheckError("answer.json: U_over_t must equal 8")
    if model.get("tprime_range_over_t") != [-0.25, 0.25] or model.get("hole_doping_range") != [0.05, 0.25]:
        raise CheckError("answer.json: parameter box does not match the problem")
    if model.get("ensemble") != "canonical" or model.get("boundary_condition") != "periodic torus":
        raise CheckError("answer.json: ensemble and boundary condition must match the problem")


def validate_claim(answer):
    claim = answer.get("claim_scope")
    if claim not in {"positive_witness", "uniform_upper_bound", "partial"}:
        raise CheckError("answer.json: invalid claim_scope")
    interval = answer.get("Tmax_interval_over_t")
    if not isinstance(interval, list) or len(interval) != 2:
        raise CheckError("answer.json: Tmax_interval_over_t must be [lower, upper]")
    lower, upper = (json_number(value, "Tmax_interval_over_t") for value in interval)
    if lower < 0 or lower > upper:
        raise CheckError("answer.json: Tmax interval must be ordered and nonnegative")
    if claim == "positive_witness":
        region = answer.get("positive_region")
        if not isinstance(region, dict):
            raise CheckError("positive_witness requires positive_region intervals")
        tp = region.get("tprime_interval_over_t")
        doping = region.get("hole_doping_interval")
        if not isinstance(tp, list) or not isinstance(doping, list) or len(tp) != 2 or len(doping) != 2:
            raise CheckError("positive_region must give two-element tprime and doping intervals")
        tp_lo, tp_hi = (json_number(v, "positive_region.tprime_interval_over_t") for v in tp)
        d_lo, d_hi = (json_number(v, "positive_region.hole_doping_interval") for v in doping)
        if not (TP_RANGE[0] <= tp_lo < tp_hi <= TP_RANGE[1] and DELTA_RANGE[0] <= d_lo < d_hi <= DELTA_RANGE[1]):
            raise CheckError("positive_region must have nonzero area inside the problem box")
        if lower < 0.05:
            raise CheckError("positive_witness interval must have lower bound at least 0.05t")
        claim_region = {"tprime": [tp_lo, tp_hi], "doping": [d_lo, d_hi]}
    elif claim == "uniform_upper_bound":
        coverage = answer.get("covered_parameter_box")
        if not isinstance(coverage, dict):
            raise CheckError("uniform_upper_bound requires a declared covered_parameter_box")
        if coverage.get("tprime_range_over_t") != list(TP_RANGE) or coverage.get("hole_doping_range") != list(DELTA_RANGE):
            raise CheckError("uniform_upper_bound must declare the whole frozen parameter box")
        if upper >= 0.05:
            raise CheckError("uniform_upper_bound interval must lie below 0.05t")
        claim_region = None
    else:
        claim_region = None
    return {"claim_scope": claim, "Tmax_interval_over_t": [lower, upper], "positive_region": claim_region}


def validate_provenance(provenance):
    methods = provenance.get("methods") if isinstance(provenance, dict) else None
    if not isinstance(methods, list) or not methods:
        raise CheckError("provenance.json: methods must be a nonempty list of method objects")
    names = []
    overlap_keys = []
    for index, method in enumerate(methods):
        if not isinstance(method, dict):
            raise CheckError(f"provenance.json: methods[{index}] must be an object")
        name = method.get("name")
        code_url = method.get("code_url")
        commit = method.get("commit")
        run_command = method.get("run_command")
        if not isinstance(name, str) or not name.strip():
            raise CheckError(f"provenance.json: methods[{index}].name is required")
        if not isinstance(code_url, str) or not code_url.startswith(("https://", "http://")):
            raise CheckError(f"provenance.json: methods[{index}].code_url must be a URL")
        if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-fA-F]{7,40}", commit):
            raise CheckError(f"provenance.json: methods[{index}].commit must be a Git hash")
        if not isinstance(run_command, str) or not run_command.strip():
            raise CheckError(f"provenance.json: methods[{index}].run_command is required")
        names.append(name.strip().lower())
        overlap_keys.append(method.get("overlap_key"))
    uncertainty = provenance.get("uncertainty_method")
    replicates = provenance.get("independent_replicates")
    if not isinstance(uncertainty, str) or not uncertainty.strip():
        raise CheckError("provenance.json: uncertainty_method is required")
    if isinstance(replicates, bool) or not isinstance(replicates, int) or replicates < 1:
        raise CheckError("provenance.json: independent_replicates must be a positive integer")
    return names, overlap_keys, replicates


def read_finite_size(directory: Path):
    columns = {
        "tprime_over_t", "delta", "T_over_t", "Lx", "Ly", "N_up", "N_down",
        "pair_twist_rad", "F_total_over_t", "energy_per_site_over_t", "density",
        "double_occ_per_site", "sigma_F_over_t",
    }
    rows = read_csv(directory / "finite_size.csv", columns)
    seen = set()
    sizes = set()
    parameter_points = set()
    temp_points = defaultdict(set)
    groups = defaultdict(dict)
    sectors = {}
    for row in rows:
        tp = number(row, "tprime_over_t", "finite_size.csv")
        delta = number(row, "delta", "finite_size.csv")
        temp = number(row, "T_over_t", "finite_size.csv")
        lx_value, ly_value = number(row, "Lx", "finite_size.csv"), number(row, "Ly", "finite_size.csv")
        nup_value, ndown_value = number(row, "N_up", "finite_size.csv"), number(row, "N_down", "finite_size.csv")
        twist = number(row, "pair_twist_rad", "finite_size.csv")
        free_energy = number(row, "F_total_over_t", "finite_size.csv")
        energy = number(row, "energy_per_site_over_t", "finite_size.csv")
        density = number(row, "density", "finite_size.csv")
        double_occ = number(row, "double_occ_per_site", "finite_size.csv")
        sigma = number(row, "sigma_F_over_t", "finite_size.csv")
        lx, ly = int(lx_value), int(ly_value)
        nup, ndown = int(nup_value), int(ndown_value)
        if not TP_RANGE[0] <= tp <= TP_RANGE[1] or not DELTA_RANGE[0] <= delta <= DELTA_RANGE[1]:
            raise CheckError("finite_size.csv contains a point outside the frozen parameter box")
        if (temp < 0 or lx_value != lx or ly_value != ly or lx < 4 or ly < 4
                or nup_value != nup or ndown_value != ndown or nup < 0 or ndown < 0
                or nup > lx * ly or ndown > lx * ly or sigma < 0 or not 0 <= double_occ <= 1):
            raise CheckError("finite_size.csv contains a nonphysical temperature, size, sector, error, or double occupancy")
        ns = lx * ly
        actual_density = (nup + ndown) / ns
        if abs(density - actual_density) > 1e-9 or abs(density - (1.0 - delta)) > 1.0 / ns + 1e-9:
            raise CheckError("finite_size.csv: density, canonical particle counts, and target doping disagree")
        key = (coordinate(tp), coordinate(delta), coordinate(temp), lx, ly, coordinate(twist))
        if key in seen:
            raise CheckError("finite_size.csv contains duplicate coordinates")
        seen.add(key)
        group = key[:5]
        sector = (nup, ndown)
        if group in sectors and sectors[group] != sector:
            raise CheckError("finite_size.csv changes canonical particle counts across twists")
        sectors[group] = sector
        if coordinate(twist) in groups[group]:
            raise CheckError("finite_size.csv has a duplicate twist in a group")
        groups[group][coordinate(twist)] = (free_energy, sigma)
        sizes.add((lx, ly))
        parameter_points.add((coordinate(tp), coordinate(delta)))
        temp_points[(coordinate(tp), coordinate(delta), lx, ly)].add(coordinate(temp))

    stiffness = {}
    twist_coverage = {}
    for group, values in groups.items():
        if 0.0 not in values:
            continue
        angles = sorted(theta for theta in values if theta > 0 and -theta in values)
        twist_coverage[group] = len(angles)
        if len(angles) < 2:
            continue
        rho_values = []
        for theta in angles:
            f_plus, e_plus = values[theta]
            f_minus, e_minus = values[-theta]
            f_zero, e_zero = values[0.0]
            curvature = (f_plus + f_minus - 2.0 * f_zero) / (theta * theta)
            sigma_curvature = math.sqrt(e_plus**2 + e_minus**2 + 4.0 * e_zero**2) / (theta * theta)
            tp, delta, temp, lx, ly = group
            aspect = lx / ly
            rho_values.append((aspect * curvature, aspect * sigma_curvature))
        # All symmetric twist pairs estimate the same zero-twist curvature.
        reference_rho, reference_sigma = rho_values[0]
        stable = all(
            abs(rho - reference_rho) <= 3.0 * math.hypot(sigma, reference_sigma)
            + 0.20 * max(abs(reference_rho), abs(rho), 1e-12)
            for rho, sigma in rho_values[1:]
        )
        tp, delta, temp, lx, ly = group
        stiffness[group] = {
            "rho_s_over_t": reference_rho,
            "sigma_rho_s_over_t": reference_sigma,
            "jump_target_over_t": 2.0 * temp / math.pi,
            "twist_pairs": len(angles),
            "twist_stable": stable,
        }
    return rows, groups, stiffness, twist_coverage, sizes, parameter_points, temp_points


def read_pair_correlations(directory: Path, finite_groups):
    rows = read_csv(directory / "pair_correlations.csv", {
        "tprime_over_t", "delta", "T_over_t", "Lx", "Ly", "r_over_a",
        "Pd_real", "Pd_imag", "sigma_abs",
    })
    grouped = defaultdict(list)
    seen = set()
    for row in rows:
        tp = number(row, "tprime_over_t", "pair_correlations.csv")
        delta = number(row, "delta", "pair_correlations.csv")
        temp = number(row, "T_over_t", "pair_correlations.csv")
        lx_value, ly_value = number(row, "Lx", "pair_correlations.csv"), number(row, "Ly", "pair_correlations.csv")
        r = number(row, "r_over_a", "pair_correlations.csv")
        sigma = number(row, "sigma_abs", "pair_correlations.csv")
        number(row, "Pd_real", "pair_correlations.csv")
        number(row, "Pd_imag", "pair_correlations.csv")
        lx, ly = int(lx_value), int(ly_value)
        if (not TP_RANGE[0] <= tp <= TP_RANGE[1] or not DELTA_RANGE[0] <= delta <= DELTA_RANGE[1]
                or r <= 0 or sigma < 0 or lx_value != lx or ly_value != ly or lx < 4 or ly < 4):
            raise CheckError("pair_correlations.csv contains an invalid parameter, error, or distance")
        if r > min(lx, ly) / 2.0 + 1e-9:
            raise CheckError("pair_correlations.csv contains distances beyond half the shorter system size")
        group = (coordinate(tp), coordinate(delta), coordinate(temp), lx, ly)
        if group not in finite_groups:
            raise CheckError("pair_correlations.csv has no matching finite_size.csv parameter/size group")
        key = group + (coordinate(r),)
        if key in seen:
            raise CheckError("pair_correlations.csv contains duplicate distances within a group")
        seen.add(key)
        grouped[group].append(row)
    fits = {group: fit for group, data in grouped.items() if (fit := fit_power_law(data)) is not None}
    return rows, grouped, fits


def read_competing_orders(directory: Path):
    rows = read_csv(directory / "competing_orders.csv", {
        "tprime_over_t", "delta", "T_over_t", "Lx", "Ly", "channel",
        "qx_over_pi", "qy_over_pi", "S_q_per_site",
    })
    groups = defaultdict(lambda: defaultdict(set))
    nonzero_groups = set()
    seen = set()
    for row in rows:
        tp = number(row, "tprime_over_t", "competing_orders.csv")
        delta = number(row, "delta", "competing_orders.csv")
        temp = number(row, "T_over_t", "competing_orders.csv")
        lx_value, ly_value = number(row, "Lx", "competing_orders.csv"), number(row, "Ly", "competing_orders.csv")
        qx, qy = number(row, "qx_over_pi", "competing_orders.csv"), number(row, "qy_over_pi", "competing_orders.csv")
        sq = number(row, "S_q_per_site", "competing_orders.csv")
        lx, ly = int(lx_value), int(ly_value)
        channel = row["channel"]
        if (not TP_RANGE[0] <= tp <= TP_RANGE[1] or not DELTA_RANGE[0] <= delta <= DELTA_RANGE[1]
                or temp < 0 or lx_value != lx or ly_value != ly or lx < 4 or ly < 4
                or not (-1 <= qx <= 1 and -1 <= qy <= 1) or sq < 0 or channel not in {"charge", "spin"}):
            raise CheckError("competing_orders.csv contains an invalid point, channel, or structure factor")
        group = (coordinate(tp), coordinate(delta), coordinate(temp), lx, ly)
        key = group + (channel, coordinate(qx), coordinate(qy))
        if key in seen:
            raise CheckError("competing_orders.csv contains duplicate channel/wave-vector rows")
        seen.add(key)
        groups[group][channel].add((coordinate(qx), coordinate(qy)))
        if sq > 1e-12:
            nonzero_groups.add((group, channel))
    return rows, groups, nonzero_groups


def check_submission(directory: Path):
    answer = read_json(directory / "answer.json")
    provenance = read_json(directory / "provenance.json")
    parse_model(answer)
    claim = validate_claim(answer)
    method_names, overlap_keys, replicates = validate_provenance(provenance)
    _, finite_groups, stiffness, twist_coverage, sizes, parameter_points, temp_points = read_finite_size(directory)
    small_reference = validate_small_cluster(directory)
    _, pair_groups, exponents = read_pair_correlations(directory, finite_groups)
    _, order_groups, nonzero_order_groups = read_competing_orders(directory)

    joint = {}
    for group, rho in stiffness.items():
        fit = exponents.get(group)
        if fit is None or not rho["twist_stable"]:
            continue
        jump = rho["jump_target_over_t"]
        jump_tol = max(3.0 * rho["sigma_rho_s_over_t"], 0.20 * jump)
        jump_matches = jump > 0 and abs(rho["rho_s_over_t"] - jump) <= jump_tol
        exponent_tol = max(3.0 * fit["sigma_eta_d"], 0.10)
        exponent_matches = fit["r_squared"] >= 0.90 and abs(fit["eta_d"] - 0.25) <= exponent_tol
        if jump_matches and exponent_matches:
            joint[group] = {"rho": rho, "pair_exponent": fit}

    # Count BKT-like raw diagnostic matches only when the stiffness and pair fit
    # have exactly the same (t', delta, T, Lx, Ly) coordinates.
    joint_parameter_temperature = defaultdict(set)
    joint_sizes_by_parameter = defaultdict(set)
    for group in joint:
        joint_parameter_temperature[group[:3]].add(group[3:])
        joint_sizes_by_parameter[group[:2]].add(group[3:])
    joint_multi_size = max((len(v) for v in joint_parameter_temperature.values()), default=0)

    # Coverage scores describe package completeness; none verifies the claimed phase.
    finite_score = 5 if finite_groups else 0
    finite_sizes_by_point = defaultdict(set)
    for tp, delta, temp, lx, ly in finite_groups:
        finite_sizes_by_point[(tp, delta, temp)].add((lx, ly))
    same_point_sizes = max((len(v) for v in finite_sizes_by_point.values()), default=0)
    if same_point_sizes >= 2:
        finite_score += 5
    if same_point_sizes >= 4:
        finite_score += 5
    if max((len(v) for v in temp_points.values()), default=0) >= 3:
        finite_score += 5

    bkt_score = 5 if stiffness else 0
    if max((len(v) for v in temp_points.values()), default=0) >= 3:
        bkt_score += 5
    if joint:
        bkt_score += 5
    if joint_multi_size >= 2:
        bkt_score += 5
    if joint_multi_size >= 4:
        bkt_score += 5

    matched_order_groups = [group for group in joint if group in order_groups]
    complete_order_groups = [
        group for group in matched_order_groups
        if all(
            len(order_groups[group].get(channel, set())) >= 4
            and (group, channel) in nonzero_order_groups
            for channel in ("charge", "spin")
        )
    ]
    order_score = 5 if complete_order_groups else 0
    if len({group[3:] for group in complete_order_groups}) >= 4:
        order_score += 5
    if len({group[:2] for group in complete_order_groups}) >= 2:
        order_score += 5

    complete_order_sizes_by_parameter = defaultdict(set)
    for group in complete_order_groups:
        complete_order_sizes_by_parameter[group[:2]].add(group[3:])

    positive_region = claim["positive_region"]
    area_parameters = set()
    if positive_region is not None:
        tp_lo, tp_hi = positive_region["tprime"]
        d_lo, d_hi = positive_region["doping"]
        area_parameters = {
            point for point, point_sizes in joint_sizes_by_parameter.items()
            if tp_lo <= point[0] <= tp_hi and d_lo <= point[1] <= d_hi and len(point_sizes) >= 4
        }
        positive_area_coverage = (
            len(area_parameters) >= 4
            and len({point[0] for point in area_parameters}) >= 2
            and len({point[1] for point in area_parameters}) >= 2
            and all(len(complete_order_sizes_by_parameter.get(point, set())) >= 4 for point in area_parameters)
        )
    else:
        positive_area_coverage = True

    uncertainty_score = 5 if replicates >= 2 else 0
    unique_methods = set(method_names)
    if len(unique_methods) >= 2 and len(overlap_keys) >= 2 and overlap_keys[0] and len(set(overlap_keys)) == 1:
        uncertainty_score += 5

    score_parts = {
        "model_and_provenance": 10,
        "small_cluster_exact_check": 20,
        "finite_size_raw_coverage": finite_score,
        "same_size_bkt_raw_diagnostics": bkt_score,
        "competing_order_raw_coverage": order_score,
        "uncertainty_and_method_overlap_disclosure": uncertainty_score,
    }
    total = sum(score_parts.values())
    complete_raw_package = (
        total >= 70 and joint_multi_size >= 4 and len(complete_order_groups) >= 4
        and positive_area_coverage
    )
    warnings = [
        "This score checks package structure and finite-data consistency, not the truth of a thermodynamic-limit claim.",
        "The checker does not establish nonzero-area superconductivity or a uniform bound over the continuous parameter box.",
        "Extrapolation, method independence, physical interpretation, and all claim scopes require expert review.",
    ]
    if not positive_area_coverage:
        warnings.append("The declared positive rectangle is not covered by same-size BKT-like and charge/spin data at four parameter points spanning both axes.")
    return {
        "valid": True,
        "package_status": "raw-evidence-package-pass" if complete_raw_package else "partial-package",
        "score": total,
        "score_parts": score_parts,
        "claim_declaration": claim,
        "claim_declaration_consistent": positive_area_coverage,
        "positive_region_qualifying_parameter_points": len(area_parameters),
        "physics_claim_verified": False,
        "thermodynamic_extrapolation_verified": False,
        "small_cluster_reference": small_reference,
        "finite_size_count": len(finite_groups),
        "distinct_sizes": sorted([list(size) for size in sizes]),
        "twist_groups_with_two_or_more_symmetric_pairs": sum(v >= 2 for v in twist_coverage.values()),
        "pair_exponent_fits": len(exponents),
        "same_size_joint_bkt_diagnostic_groups": len(joint),
        "same_parameter_temperature_joint_size_count_max": joint_multi_size,
        "competing_order_groups_at_joint_points": len(complete_order_groups),
        "warnings": warnings,
    }


def main(argv):
    if len(argv) != 2:
        print("usage: python3 checker/check.py SUBMISSION_DIR", file=sys.stderr)
        return 2
    try:
        result = check_submission(Path(argv[1]))
    except CheckError as exc:
        print(json.dumps({"valid": False, "package_status": "invalid", "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
