"""SQL queries used for transport data analysis."""

from contextlib import closing

from src.connexion import get_connection


def get_stops_by_mode():
    """Count the number of stops served by each transport mode.

    Returns:
        list[tuple]: Transport modes and corresponding stop counts.
    """
    query = """
        SELECT
            CASE r.route_type
                WHEN 0 THEN 'Tram'
                WHEN 1 THEN 'Métro'
                WHEN 2 THEN 'RER'
                ELSE 'Autres'
            END AS mode,
            COUNT(DISTINCT st.stop_id) AS stop_count
        FROM routes AS r
        JOIN trips AS t
            ON t.route_id = r.route_id
        JOIN stop_times AS st
            ON st.trip_id = t.trip_id
        GROUP BY
            r.route_type
        ORDER BY
            stop_count DESC;
    """

    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()


def get_top_routes_by_stops():
    """Retrieve the top 10 routes serving the most stops.

    Returns:
        list[tuple]: Routes ordered by the number of distinct stops served.
    """
    query = """
        SELECT
            r.route_id,
            r.route_short_name,
            r.route_long_name,
            COUNT(DISTINCT st.stop_id) AS stop_count
        FROM routes AS r
        JOIN trips AS t
            ON t.route_id = r.route_id
        JOIN stop_times AS st
            ON st.trip_id = t.trip_id
        GROUP BY
            r.route_id,
            r.route_short_name,
            r.route_long_name
        ORDER BY
            stop_count DESC
        LIMIT 10;
    """

    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()


def get_route_with_largest_amplitude():
    """Retrieve the route with the largest time amplitude.

    Returns:
        list[tuple]: Route with first and last departure times.
    """
    query = """
        SELECT
            r.route_id,
            r.route_short_name,
            MIN(st.departure_time) AS first_departure,
            MAX(st.departure_time) AS last_departure,
            MAX(
                SPLIT_PART(st.departure_time, ':', 1)::integer * 3600
                + SPLIT_PART(st.departure_time, ':', 2)::integer * 60
                + SPLIT_PART(st.departure_time, ':', 3)::integer
            )
            -
            MIN(
                SPLIT_PART(st.departure_time, ':', 1)::integer * 3600
                + SPLIT_PART(st.departure_time, ':', 2)::integer * 60
                + SPLIT_PART(st.departure_time, ':', 3)::integer
            ) AS amplitude_seconds
        FROM routes AS r
        JOIN trips AS t
            ON t.route_id = r.route_id
        JOIN stop_times AS st
            ON st.trip_id = t.trip_id
        WHERE st.departure_time IS NOT NULL
        GROUP BY
            r.route_id,
            r.route_short_name
        ORDER BY
            amplitude_seconds DESC
        LIMIT 1;
    """

    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()


def get_transfers_by_station():
    """Count the stops attached to each station.

    Returns:
        list[tuple]: Stations ordered by the number of attached stops.
    """
    query = """
        SELECT
            parent_station,
            COUNT(*) AS stop_count
        FROM stops
        WHERE parent_station IS NOT NULL
        GROUP BY
            parent_station
        ORDER BY
            stop_count DESC
        LIMIT 10;
    """

    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()
