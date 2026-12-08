# AirBnB clone - Web static

## Description
Static HTML and CSS prototype of the AirBnB clone front end, built step by
step: a header and footer, a filters box with dropdowns, and a list of places
with their details. Pages use fake content, no JavaScript, and no data loading.

## Rules followed
- W3C valid HTML and CSS
- Every CSS file is in `styles/` and every image in `images/`
- No `!important`, no id selectors, and no `img`, `embed`, or `iframe` tags
- No JavaScript

## Files
| Page | Stylesheets | Content |
| --- | --- | --- |
| `0-index.html` | inline styles | Header and footer |
| `1-index.html` | `style` tag in the head | Same layout as `0-index.html` |
| `2-index.html` | `2-common.css`, `2-header.css`, `2-footer.css` | Same layout, in CSS files |
| `3-index.html` | `3-common.css`, `3-header.css`, `3-footer.css` | Fonts, logo, browser tab icon, and borders |
| `4-index.html` | `4-common.css`, `3-header.css`, `3-footer.css`, `4-filters.css` | Container and filters box with a Search button |
| `5-index.html` | `4-common.css`, `3-header.css`, `3-footer.css`, `5-filters.css` | States and Amenities filters |
| `6-index.html` | `4-common.css`, `3-header.css`, `3-footer.css`, `6-filters.css` | Dropdowns on hover, with states and their cities |
| `7-index.html` | adds `7-places.css` | Places section with one article per place |
| `8-index.html` | uses `8-places.css` | Price, guests, bedrooms, bathrooms, owner, and description |

## Images
| File | Use |
| --- | --- |
| `images/logo.svg` | Header logo |
| `images/icon.svg` | Browser tab icon |
| `images/icon_group.svg` | Number of guests |
| `images/icon_bed.svg` | Number of bedrooms |
| `images/icon_bath.svg` | Number of bathrooms |

## Usage
Open any page in a browser, for example:
```
open 8-index.html
```
