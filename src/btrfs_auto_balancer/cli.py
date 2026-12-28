import argparse
import sys

from btrfs_auto_balancer.core import (
    EXIT_MISSING_BINARY,
    MissingBinaryError,
    get_btrfs_mounts,
    run_btrfs_balance,
)


def positive_int(value):
    """Argparse type accepting only integers greater than zero.

    Args:
        value: Raw argument string.
    """
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError(f"must be greater than zero: {value}")
    return number


def build_parser():
    """Return the argument parser for the btrfs-auto-balancer command."""
    parser = argparse.ArgumentParser(
        description=(
            "Run btrfs balance with a rising usage threshold and display its status."
        )
    )
    parser.add_argument(
        "target_usage",
        type=positive_int,
        help="The dusage and musage threshold of the last round.",
    )
    parser.add_argument(
        "usage_step",
        type=positive_int,
        help="The step added to the threshold after each round, starting at 0.",
    )
    parser.add_argument(
        "--drive_path",
        type=str,
        help=(
            "The drive path to balance (optional). If not provided, all Btrfs "
            "drives will be balanced."
        ),
    )
    return parser


def main(argv=None):
    """Balance one or all mounted btrfs filesystems.

    Args:
        argv: Argument list, defaults to sys.argv[1:].

    Returns:
        Process exit code.
    """
    args = build_parser().parse_args(argv)

    try:
        if args.drive_path:
            run_btrfs_balance(args.drive_path, args.target_usage, args.usage_step)
            return 0

        btrfs_mounts = get_btrfs_mounts()
        if not btrfs_mounts:
            print("No Btrfs filesystems found.")
            return 1

        for drive_path in btrfs_mounts:
            run_btrfs_balance(drive_path, args.target_usage, args.usage_step)
    except MissingBinaryError as error:
        print(f"Error: {error}", file=sys.stderr)
        return EXIT_MISSING_BINARY

    return 0
