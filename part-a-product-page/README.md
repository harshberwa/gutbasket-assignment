# Daily Brew – Premium Cold Brew Product Page

A responsive, JSON-driven product page built with React and Vite.

## Features

- Reusable product page component.
- Product content loaded from separate JSON files.
- Classic and Hazelnut Cold Brew products.
- Date-based promotional offer banner.
- Premium coffee-inspired design.
- Responsive mobile-first layout.
- Product benefits, ingredients, serving instructions, FAQs and reviews.
- Custom browser title and favicon.

## Tech Stack

- React
- Vite
- JavaScript
- CSS
- JSON

## Getting Started

### Prerequisites

- Node.js
- npm

### Installation

```bash
npm install
npm run dev
```

Open the local URL shown in your terminal.

## Production Build

```bash
npm run build
```

The production files are generated inside the `dist` directory.

## Project Structure

```text
part-a-product-page/
├── public/
│   └── favicon.svg
├── src/
│   ├── components/
│   │   ├── OfferBanner.jsx
│   │   └── ProductPage.jsx
│   ├── data/
│   │   ├── classic.json
│   │   ├── hazelnut.json
│   │   └── offer.json
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── main.jsx
├── index.html
├── package.json
└── vite.config.js
```

## Sample Data

Product information and promotional offer settings are maintained separately in JSON files, allowing the same product page template to render different products.

Product reviews and product details are sample assignment data, not verified customer feedback or commercial product claims.
