# Suggestions & Ideas

## Bugs to Fix

- [x] **SweetAlert2 not imported** — replaced with silent cancel.
- [x] **`delete` opens its own DB session** — fixed, uses `get_session` dep.
- [x] **Bootstrap JS not loaded** — bundled bootstrap.bundle.min.js locally, added to template.
- [x] **Edit save reloaded the whole page** — update route now returns `row.html` partial; edited row swaps in-place via HTMX.
- [x] **`/` is a placeholder** — root route now redirects to `/inventory`.

## Tech Debt

- [x] **`@app.on_event("startup")` is deprecated** — migrated to `lifespan` context manager.
- [x] **No IP address validation** — added `field_validator` using `ipaddress.ip_address()` in `InventoryBase`.
- [x] **nginx upstream caching** — added `resolver 10.89.0.1 valid=10s` and `set $upstream fastapi` so nginx re-resolves the fastapi hostname dynamically on each request.

## UI / UX

- [x] **Sort and filter on the table** — click any column header to sort asc/desc; search bar filters live across name, hostname, IP, type, role, location, notes.
- [x] **Dark mode** — toggle in the navbar, persisted to localStorage. Uses Bootstrap `data-bs-theme` + custom CSS variable overrides.

## Larger Features

- [ ] **Network scan / auto-discovery** — `nmap` integration to populate inventory from a subnet scan.
- [ ] **Up/down history** — a separate `state_log` table to track when devices changed state, with a simple timeline view.
