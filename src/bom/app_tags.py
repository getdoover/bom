"""Current values shown in the UI, plus the bookkeeping kept between runs."""

from pydoover import tags
from pydoover.tags import Tag


class BomTags(tags.Tags):
    river_level = tags.Number(default=None)
    river_level_time = tags.Number(default=None)  # ms since epoch
    river_trend = tags.String(default=None)
    river_datum = tags.String(default=None)
    river_flood_class = tags.String(default=None)
    river_ranges = Tag("array", default=[])  # flood bands, from config
    river_flow = tags.Number(default=None)  # in river_flow_units
    river_flow_cumec = tags.Number(default=None)  # the same reading as published, m³/s
    river_flow_units = tags.String(default=None)
    river_flow_time = tags.Number(default=None)  # ms since epoch
    river_flow_ranges = Tag("array", default=[])  # bands, in river_flow_units

    rain_15min = tags.Number(default=None)
    rain_last_hour = tags.Number(default=None)
    rain_since_9am = tags.Number(default=None)
    rain_time = tags.Number(default=None)  # ms since epoch
    rain_period_s = tags.Number(default=None)  # accumulation period of the rain feed

    weather_temp = tags.Number(default=None)
    weather_apparent_temp = tags.Number(default=None)
    weather_dew_point = tags.Number(default=None)
    weather_humidity = tags.Number(default=None)
    weather_pressure = tags.Number(default=None)  # hPa, mean sea level
    weather_wind_dir = tags.String(default=None)
    weather_wind_speed = tags.Number(default=None)  # km/h
    weather_wind_gust = tags.Number(default=None)  # km/h
    weather_time = tags.Number(default=None)  # ms since epoch
    weather_station = tags.String(default=None)

    status = tags.String(default=None)
    # Which sources this device is set up with, e.g. "river,rain,weather":
    # river, rain, weather and/or flow. Dashboards go by this, not by which
    # readings happen to have arrived.
    sources = tags.String(default=None)

    # Warning indicators are hidden while these hold (True = nothing to warn about).
    river_level_ok = tags.Boolean(default=True)
    river_flow_ok = tags.Boolean(default=True)
    rain_ok = tags.Boolean(default=True)
    weather_ok = tags.Boolean(default=True)
    flood_ok = tags.Boolean(default=True)

    # Bookkeeping: the 9am rain day that rain_since_9am belongs to, and the
    # flood levels looked up from BOM's map pages (re-checked once a day).
    rain_day = tags.String(default=None)
    flood_map_page = tags.String(default=None)
    flood_map_levels = Tag("array", default=[])
    flood_map_checked = tags.String(default=None)
    # Flow thresholds (m³/s) from the gauge's record, and when they were last
    # worked out (a month, or fail:<date> to retry the next day).
    flow_stats = Tag("object", default={})
    flow_stats_checked = tags.String(default=None)
    # The UI layout last published (see app_ui.layout), to republish on change.
    ui_layout = tags.String(default=None)
    # The gauge the WaterNSW integration should fetch for this device.
    waternsw_site = tags.String(default=None)
    # The hour (UTC, e.g. 2026-10-30T02) of the last Qld WMIP fetch; WMIP is
    # asked once an hour, from hh:25, as its service guide asks.
    wmip_checked = tags.String(default=None)
