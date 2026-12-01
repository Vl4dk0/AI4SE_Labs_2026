# dragon-rider-web/src/main/resources/static/js

Scripts of the Thymeleaf console.

## Files
- `dragon-rider.js` - console logic: AJAX enable/disable, permissions, custom properties, fixed values, modal filling from `api/features/{uid}` and `api/properties/{name}`, charts, audit toggle.
- `base.js` - subnavbar dropdown alignment.
- `dragon-rider-client.js` - stub client object demo; not referenced by any view.
- `bootstrap.js`, `bootstrap-datetimepicker.min.js` - vendor Bootstrap 2.3.2 and date picker.
- `jquery.dataTables.min.js` - vendor DataTables 1.10.12.

## Subfolders
- [jqplot/AGENTS.md](jqplot/AGENTS.md) - jqPlot charting library.
- [jquery/AGENTS.md](jquery/AGENTS.md) - jQuery.

## Notes
- `dragon-rider.js` names functions `dragon-rider_*`; the hyphen is a syntax error (confirmed with `node --check`), so the whole file fails to load, including `toggle()`. Views call these names too.
