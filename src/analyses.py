"""Display and format transport data analysis results."""

from src.requetes import (
    get_route_with_largest_amplitude,
    get_stops_by_mode,
    get_top_routes_by_stops,
    get_transfers_by_station,
)


def display_stops_by_mode():
    """Display the number of stops by transport mode."""
    results = get_stops_by_mode()

    print("\n=== Nombre d'arrêts par mode ===")

    for mode, stop_count in results:
        print(f"{mode}: {stop_count} arrêts")


def display_top_routes_by_stops():
    """Display the top 10 routes serving the most stops."""
    results = get_top_routes_by_stops()

    print("\n=== Top 10 des lignes desservant le plus d'arrêts ===")

    for rank, (route_id, short_name, long_name, stop_count) in enumerate(
        results, start=1
    ):
        route_name = short_name or long_name or route_id

        print(f"{rank}. {route_name}: {stop_count} arrêts")


def display_route_with_largest_amplitude():
    """Display the route with the largest time amplitude."""
    results = get_route_with_largest_amplitude()

    print("\n=== Ligne avec la plus grande amplitude horaire ===")

    if not results:
        print("Aucune donnée disponible.")
        return

    (
        route_id,
        short_name,
        first_departure,
        last_departure,
        amplitude_seconds,
    ) = results[0]

    route_name = short_name or route_id

    hours, remainder = divmod(amplitude_seconds, 3600)
    minutes, _ = divmod(remainder, 60)

    print(f"Ligne : {route_name}")
    print(f"Premier passage : {first_departure}")
    print(f"Dernier passage : {last_departure}")
    print(f"Amplitude : {hours}h{minutes:02d}")


def display_transfers_by_station():
    """Display the number of stops attached to each station."""
    results = get_transfers_by_station()

    print("\n=== Correspondances par station ===")

    for station, stop_count in results:
        print(f"{station}: {stop_count} arrêts")
