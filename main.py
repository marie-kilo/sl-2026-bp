"""Application entry point for transport data analysis."""

from src.analyses import (
    display_route_with_largest_amplitude,
    display_stops_by_mode,
    display_top_routes_by_stops,
    display_transfers_by_station,
)


def main():
    """Run all transport data analyses."""
    display_stops_by_mode()
    display_top_routes_by_stops()
    display_route_with_largest_amplitude()
    display_transfers_by_station()


if __name__ == "__main__":
    main()
