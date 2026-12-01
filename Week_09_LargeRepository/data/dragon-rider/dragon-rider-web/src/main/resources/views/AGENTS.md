# dragon-rider-web/src/main/resources/views

Thymeleaf templates, resolved as `view-<name>.html` by `DragonRiderServlet`.

## Files
- `view-home.html` - dashboard of stores, monitoring, security, cache; export link and import/schema/cache modals.
- `view-features.html` - feature table and feature/property modals.
- `view-properties.html` - property table and modals.
- `view-settings.html` - audit on/off switch.
- `view-audit.html` - audit trail table with date window.
- `view-featureUsage.html` - hit pie and bar charts (`api/featureUsage/...`).
- `view-timeSeries.html` - usage over time (`api/timeSeries`).
- `view-infos.html` - about page with backend logos.
- `view-404.html` - not found page.
- `view-header.html` - fragment `head` (CSS, JS, title).
- `view-navbar.html` - fragment `navbar`, language menu and `subnavbar*` fragments.
- `view-messages.html` - fragment `messagebar` (`msgType`, `msgInfo`).
- `view-modal-features.html` - fragments modal-import, -edit, -create, -deleteFeature, -toggle, -rename, -copy.
- `view-modal-home.html` - fragments modal-createSchema, modal-clearCache.
- `view-modal-properties.html` - fragments modal-createProperty, -deleteProperty, -updateProperty, -rename, -copy.

## Subfolders
None.

## Notes
- Forms select the action with a hidden `op` field handled by the matching controller.
- `view-home.html` uses `${homebean.relic-vault}` and `view-features.html` uses `${feat.toggle-doctrine}`; in an expression the hyphen reads as minus, and the Java getters are `getRelicVault` and `getToggleDoctrine`, so these look broken.
