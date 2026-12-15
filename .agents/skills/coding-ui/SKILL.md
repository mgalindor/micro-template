---
name: coding-ui
description: "UI and UX guidelines for the web frontend. Trigger: when the user asks to create, build, add, change, restyle, or review any screen, page, form, table, modal, button, or navigation in the frontend"
metadata:
    type: skill
    version: "1.1.0"
    updated-at: "2026-12-14"
    author:
      name: "Miguel Galindo Rodriguez"
      email: "mgldrz@gmail.com"
---

# Critical Patterns

- Every form validates: required, length, and format. Backend stays the source of truth; frontend rules must match it.
- Required fields get a red `*` (`aria-hidden`) plus a "* Required fields" note in the form.
- Invalid fields turn red only after interaction (`:user-invalid`), and so does their hint.
- Reuse shared control styles and `data-variant`/`data-size`; never style a one-off control.
- Use native elements first (`dialog`, `select`, constraint validation). Load the web guidance skill for HTML/CSS/JS.

# Forms

- Define each rule once per feature (constants file) and reuse it for `minLength`, `maxLength`, `pattern`, `title`, and the visible hint under the field (`aria-describedby`).
- Defaults: username 3-30, letters/digits/`. _ -`, starts alphanumeric; password 8-72, one letter and one digit, no spaces; email valid, max 254. Login has no format rules.
- Show server errors inside the form or dialog that triggered them, never only behind a modal. Show `detail`, never technical messages.
- Disable submit while sending. Keep typed data on failure. Reset form state with a changing `key`.

# Buttons

- `primary` one per view or dialog, `danger` to confirm destructive actions, `ghost` for Cancel, default for the rest. `data-size="sm"` in rows and pagination.
- Label names the action ("Disable"); never rely on color alone.

# Tables and lists

- Bordered scrollable region with `aria-label`; statuses as badges, multi-values (roles) as pills.
- Debounced filter (about 300 ms) resetting to page 1; Previous/Next with "Page X of Y".
- Always handle loading, empty, and error states. Stack as cards on narrow containers.
- Show row actions only when the user is allowed.

# Dialogs

- Native `<dialog>` with `showModal()`; `aria-labelledby`; `autoFocus` on Cancel.
- Confirm every destructive action, naming the target and the consequence.

# Layout and navigation

- Title bar always; collapsible sidebar (icons, tooltips, state in `localStorage`) only when authenticated, with user and Sign out at the bottom.
- Register modules in one list (path, title, description, icon, role); sidebar and home cards read it.
- App fills the window; guard private routes and keep the original destination.

# Multi-select

- Removable pills plus a native `<select>` listing remaining options; one hidden input per value. Avoid checkbox lists.

# Accessibility

- Every input has a `<label>`; icon-only controls have an accessible name; visible focus ring; full keyboard support.
- Contrast 4.5:1 in light and dark; respect `prefers-reduced-motion`.

# Code structure

- Folder per feature (page, CSS Module, validation constants, small components). Global tokens for colors, radius, focus ring.
- HTTP only through the API layer; typed camelCase interfaces mirror backend responses.
