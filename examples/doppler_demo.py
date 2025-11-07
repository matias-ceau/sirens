#!/usr/bin/env python3
"""Demo script showing Doppler effect simulation with French sirens.

This script demonstrates the Doppler effect by generating three siren samples:
1. Stationary police siren (no Doppler effect)
2. Police car passing by at city speed (50 km/h)
3. Police car passing by at highway speed (108 km/h)
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from sirens import Siren


def main():
    """Generate Doppler effect demonstration files."""
    print("=== Doppler Effect Demonstration ===\n")

    # Example 1: Stationary siren
    print("Generating stationary police siren...")
    siren_stationary = Siren(
        name="police",
        total_duration=10,
        velocity=0,  # Stationary
        distance=20
    )
    filename1 = siren_stationary.write("police_stationary.wav")
    print(f"  ✓ Saved to: {filename1}")
    print(f"  ✓ No Doppler effect (velocity = 0 m/s)\n")

    # Example 2: City speed (50 km/h = ~14 m/s)
    print("Generating police car passing by at city speed (50 km/h)...")
    siren_city = Siren(
        name="police",
        total_duration=10,
        velocity=14,  # ~50 km/h
        distance=20
    )
    filename2 = siren_city.write("police_passby_city.wav")
    print(f"  ✓ Saved to: {filename2}")
    print(f"  ✓ Velocity: 14 m/s (50 km/h)")
    print(f"  ✓ Moderate Doppler effect\n")

    # Example 3: Highway speed (108 km/h = 30 m/s)
    print("Generating police car passing by at highway speed (108 km/h)...")
    siren_highway = Siren(
        name="police",
        total_duration=10,
        velocity=30,  # ~108 km/h
        distance=20
    )
    filename3 = siren_highway.write("police_passby_highway.wav")
    info = siren_highway.get_info()
    print(f"  ✓ Saved to: {filename3}")
    print(f"  ✓ Velocity: 30 m/s (108 km/h)")
    print(f"  ✓ Significant Doppler effect")
    print(f"  ✓ Distance: {info['distance']} meters\n")

    # Example 4: Firefighter passing by
    print("Generating firefighter siren passing by...")
    siren_fire = Siren(
        name="firefighter",
        total_duration=10,
        velocity=25,  # ~90 km/h
        distance=15
    )
    filename4 = siren_fire.write("firefighter_passby.wav")
    print(f"  ✓ Saved to: {filename4}")
    print(f"  ✓ Velocity: 25 m/s (90 km/h)")
    print(f"  ✓ Closer distance (15m) for stronger effect\n")

    # Example 5: SAMU ambulance with night mode
    print("Generating SAMU ambulance passing by at night...")
    siren_samu = Siren(
        name="samu",
        total_duration=10,
        velocity=22,  # ~80 km/h
        distance=25,
        night_mode=True  # Reduced volume for night
    )
    filename5 = siren_samu.write("samu_passby_night.wav")
    print(f"  ✓ Saved to: {filename5}")
    print(f"  ✓ Velocity: 22 m/s (80 km/h)")
    print(f"  ✓ Night mode enabled (reduced volume)")
    print(f"  ✓ Estimated dB: {siren_samu._estimate_db()} dB\n")

    print("=" * 50)
    print("All demonstration files generated successfully!")
    print("\nTo hear the difference:")
    print("  1. Listen to police_stationary.wav (no Doppler)")
    print("  2. Listen to police_passby_city.wav (moderate Doppler)")
    print("  3. Listen to police_passby_highway.wav (strong Doppler)")
    print("\nYou should notice:")
    print("  - Higher pitch when the vehicle approaches")
    print("  - Lower pitch when the vehicle recedes")
    print("  - Smooth transition through closest approach")
    print("=" * 50)


if __name__ == "__main__":
    main()
