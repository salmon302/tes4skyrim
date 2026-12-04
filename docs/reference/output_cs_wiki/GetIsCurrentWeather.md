---
id: getiscurrentweather
title: GetIsCurrentWeather
source_url: https://ck.uesp.net/wiki/GetIsCurrentWeather
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links: []
---

**Syntax:**

```
GetIsCurrentWeather WeatherID
getweather WeatherID
```

**Example:**

```
GetIsCurrentWeather Thunderstorm
```

Returns 1 if the current weather matches the parameter. Note that this will return true as soon as the weather starts transitioning into the specified weather (even if it isn't finished with the transition yet).

