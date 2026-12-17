"""Kinematics helpers shared by the Combine and game pipelines."""
import numpy as np
from scipy.signal import savgol_filter

G_YD = 9.80665 / 0.9144  # 1 g in yd/s^2

def kinematics(x, y, dt=0.1, win=7, poly=2):
    """Velocity and acceleration from positions with a Savitzky-Golay fit.
    Returns speed, tangential accel, lateral accel (signed, + is a left turn), all in yards and seconds."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    if len(x) < win:
        n = len(x); z = np.full(n, np.nan); return z, z, z
    vx = savgol_filter(x, win, poly, deriv=1, delta=dt); vy = savgol_filter(y, win, poly, deriv=1, delta=dt)
    ax = savgol_filter(x, win, poly, deriv=2, delta=dt); ay = savgol_filter(y, win, poly, deriv=2, delta=dt)
    s = np.hypot(vx, vy); s_safe = np.where(s < 1e-6, np.nan, s)
    at = (vx * ax + vy * ay) / s_safe
    an = (vx * ay - vy * ax) / s_safe
    return s, at, an

def rolling_mean(v, k):
    v = np.asarray(v, float)
    if len(v) < k: return np.full(len(v), np.nan)
    c = np.convolve(np.nan_to_num(v), np.ones(k) / k, mode="same")
    bad = np.convolve(np.isnan(v).astype(float), np.ones(k), mode="same") > 0
    c[bad] = np.nan
    h = k // 2; c[:h] = np.nan; c[len(c) - h:] = np.nan
    return c
