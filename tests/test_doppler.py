#!/usr/bin/env python3
"""Test Doppler effect functionality."""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from sirens.utils import apply_doppler_to_position


def test_doppler_shift_stationary():
    """Test that velocity=0 produces no Doppler shift."""
    print("Testing stationary vehicle (velocity=0)...")
    base_freq = 435  # Hz
    velocity = 0  # m/s (stationary)
    distance = 10  # meters

    # Test at different positions
    positions = [0, 0.25, 0.5, 0.75, 1.0]
    for pos in positions:
        shifted = apply_doppler_to_position(base_freq, velocity, distance, pos, 10, 44100)
        if abs(shifted - base_freq) < 0.01:
            print(f"  ✓ Position {pos}: {shifted:.2f} Hz (no shift, as expected)")
        else:
            print(f"  ✗ Position {pos}: {shifted:.2f} Hz (expected {base_freq} Hz)")
            return False

    return True


def test_doppler_shift_approaching():
    """Test that approaching vehicle has higher frequency."""
    print("\nTesting approaching vehicle...")
    base_freq = 435  # Hz
    velocity = 30  # m/s (~108 km/h, typical emergency vehicle speed)
    distance = 10  # meters

    # Position 0 = approaching
    shifted = apply_doppler_to_position(base_freq, velocity, distance, 0, 10, 44100)

    if shifted > base_freq:
        print(f"  ✓ Approaching: {shifted:.2f} Hz (higher than {base_freq} Hz)")
        return True
    else:
        print(f"  ✗ Approaching: {shifted:.2f} Hz (should be higher than {base_freq} Hz)")
        return False


def test_doppler_shift_receding():
    """Test that receding vehicle has lower frequency."""
    print("\nTesting receding vehicle...")
    base_freq = 435  # Hz
    velocity = 30  # m/s
    distance = 10  # meters

    # Position 1 = receding
    shifted = apply_doppler_to_position(base_freq, velocity, distance, 1.0, 10, 44100)

    if shifted < base_freq:
        print(f"  ✓ Receding: {shifted:.2f} Hz (lower than {base_freq} Hz)")
        return True
    else:
        print(f"  ✗ Receding: {shifted:.2f} Hz (should be lower than {base_freq} Hz)")
        return False


def test_doppler_shift_closest_approach():
    """Test that at closest approach, frequency is approximately base frequency."""
    print("\nTesting closest approach...")
    base_freq = 435  # Hz
    velocity = 30  # m/s
    distance = 10  # meters

    # Position 0.5 = closest approach
    shifted = apply_doppler_to_position(base_freq, velocity, distance, 0.5, 10, 44100)

    # At closest approach, the radial velocity component is 0, so frequency should be close to base
    if abs(shifted - base_freq) < 1.0:  # Allow 1 Hz tolerance
        print(f"  ✓ Closest approach: {shifted:.2f} Hz (≈ {base_freq} Hz)")
        return True
    else:
        print(f"  ✗ Closest approach: {shifted:.2f} Hz (should be ≈ {base_freq} Hz)")
        return False


def test_doppler_realistic_values():
    """Test with realistic emergency vehicle parameters."""
    print("\nTesting realistic emergency vehicle scenario...")
    base_freq = 435  # Hz (police siren)
    velocity = 30  # m/s (~108 km/h)
    distance = 20  # meters from road

    print(f"  Base frequency: {base_freq} Hz")
    print(f"  Vehicle velocity: {velocity} m/s ({velocity * 3.6:.1f} km/h)")
    print(f"  Distance from road: {distance} m")

    # Calculate shift at different positions
    approaching = apply_doppler_to_position(base_freq, velocity, distance, 0.0, 10, 44100)
    closest = apply_doppler_to_position(base_freq, velocity, distance, 0.5, 10, 44100)
    receding = apply_doppler_to_position(base_freq, velocity, distance, 1.0, 10, 44100)

    print(f"  Approaching: {approaching:.2f} Hz (+{approaching - base_freq:.2f} Hz)")
    print(f"  Closest: {closest:.2f} Hz ({closest - base_freq:+.2f} Hz)")
    print(f"  Receding: {receding:.2f} Hz ({receding - base_freq:.2f} Hz)")

    # Verify logical progression
    if approaching > base_freq and receding < base_freq:
        print("  ✓ Doppler shift progression is correct")
        return True
    else:
        print("  ✗ Doppler shift progression is incorrect")
        return False


def test_siren_integration():
    """Test that Siren class accepts velocity parameter."""
    print("\nTesting Siren class integration...")
    try:
        from sirens import Siren

        # Create a siren with Doppler effect
        siren = Siren(name="police", total_duration=2, velocity=30, distance=20)

        # Check that velocity is stored
        if siren.velocity == 30:
            print("  ✓ Velocity parameter accepted and stored")
        else:
            print(f"  ✗ Velocity not stored correctly: {siren.velocity}")
            return False

        # Generate samples
        if len(siren.samples) > 0:
            print(f"  ✓ Signal generated with {len(siren.samples)} samples")
        else:
            print("  ✗ Signal generation failed")
            return False

        # Check info
        info = siren.get_info()
        if 'velocity' in info and info['velocity'] == 30:
            print(f"  ✓ Velocity appears in info: {info['velocity']} m/s")
        else:
            print("  ✗ Velocity not in info or incorrect")
            return False

        return True
    except Exception as e:
        print(f"  ✗ Integration test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all Doppler effect tests."""
    print("=== Doppler Effect Test Suite ===\n")

    tests = [
        ("Stationary Vehicle", test_doppler_shift_stationary),
        ("Approaching Vehicle", test_doppler_shift_approaching),
        ("Receding Vehicle", test_doppler_shift_receding),
        ("Closest Approach", test_doppler_shift_closest_approach),
        ("Realistic Values", test_doppler_realistic_values),
        ("Siren Integration", test_siren_integration),
    ]

    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n✗ Test '{test_name}' crashed: {e}")
            import traceback
            traceback.print_exc()
            results.append((test_name, False))

    # Summary
    print("\n" + "=" * 50)
    print("Test Summary:")
    print("=" * 50)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"{status}: {test_name}")

    print(f"\n{passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All Doppler effect tests passed!")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
