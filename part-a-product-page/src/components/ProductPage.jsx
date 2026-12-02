function ProductPage({ product }) {
	const savings = product.mrp - product.price;
	const discount = Math.round((savings / product.mrp) * 100);

	return (
		<main className="product-page">
			<section className="product-hero">
				<div className="product-visual">
					<div className="bottle-glow">
						<div className="coffee-bottle">
							<div className="bottle-cap" />
							<div className="bottle-neck" />
							<div className="bottle-body">
								<div className="bottle-label">
									<span className="label-brand">
										DAILY BREW
									</span>
									<span className="label-divider" />
									<strong>
										{product.id.includes("hazelnut")
											? "HAZELNUT"
											: "CLASSIC"}
									</strong>
									<span className="label-coffee">
										COLD BREW
									</span>
									<span className="label-volume">200 ML</span>
								</div>
							</div>
						</div>
						<span className="visual-caption">
							CRAFTED FOR COFFEE LOVERS
						</span>
					</div>
				</div>

				<div className="product-details">
					<span className="product-badge">{product.badge}</span>

					<p className="product-eyebrow">THE DAILY BREW COLLECTION</p>

					<h1>{product.name}</h1>

					<p className="product-subtitle">{product.subtitle}</p>

					<p className="product-pack">{product.packSize}</p>

					<div className="product-rating">
						<span>★★★★★</span>
						<strong>{product.reviews.averageRating}/5</strong>
						<small>({product.reviews.totalReviews} reviews)</small>
					</div>

					<div className="product-price">
						<strong>₹{product.price}</strong>
						<del>₹{product.mrp}</del>
						<span>{discount}% OFF</span>
					</div>

					<p className="product-savings">
						You save ₹{savings} on this pack
					</p>

					<div className="product-trust">
						<span>✓ Ready to drink</span>
						<span>✓ Convenient 6-pack</span>
					</div>
				</div>
			</section>

			<section className="product-information">
				<div className="section-heading">
					<span>THE EXPERIENCE</span>
					<h2>Made for your coffee moments.</h2>
					<p>Discover what makes every sip special.</p>
				</div>

				<div className="benefit-grid">
					{product.benefits.map((benefit, index) => (
						<article className="benefit-card" key={benefit.title}>
							<span className="benefit-number">0{index + 1}</span>
							<h3>{benefit.title}</h3>
							<p>{benefit.description}</p>
						</article>
					))}
				</div>

				<div className="detail-grid">
					<article className="detail-card">
						<span className="detail-eyebrow">WHAT'S INSIDE</span>
						<h2>Simple ingredients.</h2>
						<ul>
							{product.ingredients.map((ingredient) => (
								<li key={ingredient}>{ingredient}</li>
							))}
						</ul>
					</article>

					<article className="detail-card">
						<span className="detail-eyebrow">
							YOUR PERFECT POUR
						</span>
						<h2>How to enjoy.</h2>
						<ol>
							{product.serving.map((step) => (
								<li key={step}>{step}</li>
							))}
						</ol>
					</article>
				</div>

				<div className="faq-section">
					<div className="section-heading">
						<span>GOOD TO KNOW</span>
						<h2>Frequently asked questions.</h2>
					</div>

					{product.faqs.map((faq, index) => (
						<details className="faq-item" key={faq.question}>
							<summary>
								<span>{faq.question}</span>
								<span className="faq-number">0{index + 1}</span>
							</summary>
							<p>{faq.answer}</p>
						</details>
					))}
				</div>

				<div className="reviews-section">
					<div className="section-heading">
						<span>THE LOVE IS REAL</span>
						<h2>What coffee lovers say.</h2>
					</div>

					<div className="reviews-summary">
						<strong>{product.reviews.averageRating}</strong>
						<div>
							<span>★★★★★</span>
							<p>
								Based on {product.reviews.totalReviews} reviews
							</p>
						</div>
					</div>

					<div className="reviews-grid">
						{product.reviews.items.map((review) => (
							<article
								className="review-card"
								key={review.name + review.title}
							>
								<span>{"★".repeat(review.rating)}</span>
								<h3>{review.title}</h3>
								<p>{review.comment}</p>
								<small>— {review.name}</small>
							</article>
						))}
					</div>
				</div>
			</section>
		</main>
	);
}

export default ProductPage;
