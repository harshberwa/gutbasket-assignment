import { useState } from "react";

import ProductPage from "./components/ProductPage";
import OfferBanner from "./components/OfferBanner";

import classicProduct from "./data/classic.json";
import hazelnutProduct from "./data/hazelnut.json";
import offer from "./data/offer.json";

import "./App.css";

function App() {
	const [selectedProduct, setSelectedProduct] = useState("classic");

	const product =
		selectedProduct === "classic" ? classicProduct : hazelnutProduct;

	return (
		<div className="app">
			<OfferBanner offer={offer} />

			<header className="site-header">
				<h2>Daily Brew</h2>
				<p>Good coffee. Better moments.</p>
			</header>

			<nav className="product-switcher">
				<button
					className={selectedProduct === "classic" ? "active" : ""}
					onClick={() => setSelectedProduct("classic")}
				>
					Classic Cold Brew
				</button>

				<button
					className={selectedProduct === "hazelnut" ? "active" : ""}
					onClick={() => setSelectedProduct("hazelnut")}
				>
					Hazelnut Cold Brew
				</button>
			</nav>

			<ProductPage product={product} />

			<footer>
				<p>© 2026 Daily Brew. All rights reserved.</p>
			</footer>
		</div>
	);
}

export default App;
