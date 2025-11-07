"""Utility functions for siren processing."""

import math
import numpy as np


def envelope(samples, attack, decay, sample_rate):
    """Apply an attack/decay envelope to a sample array.

    Args:
        samples: Audio samples to process
        attack: Attack time in seconds
        decay: Decay time in seconds
        sample_rate: Audio sample rate in Hz

    Returns:
        List of processed samples with envelope applied
    """
    attack_samples = int(attack * sample_rate)
    decay_samples = int(decay * sample_rate)
    total_samples = len(samples)

    # Create envelope
    env = np.ones(total_samples)

    # Apply attack
    if attack_samples > 0:
        env[:attack_samples] = np.linspace(0, 1, attack_samples)

    # Apply decay
    if decay_samples > 0 and total_samples > decay_samples:
        env[-decay_samples:] = np.linspace(1, 0, decay_samples)

    # Apply envelope to samples
    return [samples[i] * env[i] for i in range(total_samples)]


def estimate_db(max_db_at_source, distance, night_mode=False):
    """Estimate the actual dB level based on distance and night mode.

    Args:
        max_db_at_source: Maximum dB level at the source
        distance: Distance from the source in meters
        night_mode: Whether night mode is enabled (limits to 90dB)

    Returns:
        Estimated dB level at the listener
    """
    if distance <= 0:
        return max_db_at_source

    # Basic inverse square law for sound propagation
    db_reduction = 20 * math.log10(max(1, distance))
    estimated_db = max_db_at_source - db_reduction

    # Additional reduction for night mode
    if night_mode:
        estimated_db = min(estimated_db, 90)  # Brussels standard night limit

    return round(estimated_db, 1)


def calculate_doppler_shift(base_freq, velocity, distance, time, sample_rate):
    """Calculate Doppler-shifted frequency for a passing vehicle.

    Models a vehicle passing by at constant velocity at a given perpendicular distance.
    The vehicle travels along a straight line, with closest approach at time 0.

    Args:
        base_freq: Base frequency in Hz
        velocity: Velocity of the vehicle in m/s (positive = approaching then receding)
        distance: Perpendicular distance from listener to vehicle path in meters
        time: Time in seconds (0 = closest approach)
        sample_rate: Sample rate in Hz

    Returns:
        numpy array of Doppler-shifted frequencies for each sample
    """
    SPEED_OF_SOUND = 343.0  # m/s at 20°C

    # Position of vehicle along its path (x-axis)
    # Negative time means approaching, positive means receding
    num_samples = int(abs(time) * sample_rate)

    if num_samples == 0:
        return np.array([base_freq])

    # Create time array
    if time < 0:
        # Vehicle approaching (moving from negative x toward 0)
        t_start = time
        t_end = 0
    else:
        # Vehicle receding (moving from 0 to positive x)
        t_start = 0
        t_end = time

    t_array = np.linspace(t_start, t_end, num_samples)

    # Position of vehicle at each time
    x_position = velocity * t_array

    # Distance from listener at each time
    r = np.sqrt(x_position**2 + distance**2)

    # Radial velocity component (positive = moving away, negative = approaching)
    v_radial = velocity * x_position / r

    # Doppler shift formula for moving source
    # f_observed = f_source * v_sound / (v_sound + v_radial)
    shifted_freq = base_freq * SPEED_OF_SOUND / (SPEED_OF_SOUND + v_radial)

    return shifted_freq


def apply_doppler_to_position(base_freq, velocity, distance, position, total_duration, sample_rate):
    """Calculate Doppler shift for a vehicle at a specific position in its pass-by.

    Args:
        base_freq: Base frequency in Hz
        velocity: Velocity of the vehicle in m/s
        distance: Perpendicular distance from listener to vehicle path in meters
        position: Position in the pass-by (0 = approaching, 0.5 = closest, 1 = receding)
        total_duration: Total duration of the simulation in seconds
        sample_rate: Sample rate in Hz

    Returns:
        Doppler-shifted frequency in Hz
    """
    SPEED_OF_SOUND = 343.0  # m/s at 20°C

    if velocity == 0:
        return base_freq

    # Map position (0 to 1) to time (-total_duration/2 to +total_duration/2)
    # position 0 = fully approaching
    # position 0.5 = closest approach
    # position 1 = fully receding
    time = (position - 0.5) * total_duration

    # Vehicle position along path
    x = velocity * time

    # Distance from listener
    r = math.sqrt(x**2 + distance**2)

    # Radial velocity component
    v_radial = velocity * x / r

    # Doppler shift
    shifted_freq = base_freq * SPEED_OF_SOUND / (SPEED_OF_SOUND + v_radial)

    return shifted_freq
