function OfferBanner({ offer }) {
	if (!offer || !offer.enabled) {
		return null;
	}

	const today = new Date();
	const startDate = new Date(`${offer.startDate}T00:00:00`);
	const endDate = new Date(`${offer.endDate}T23:59:59`);

	const isActive = today >= startDate && today <= endDate;

	if (!isActive) {
		return null;
	}

	return (
		<aside className="offer-banner">
			<div>
				<strong>{offer.message}</strong>
				<p>{offer.description}</p>
			</div>

			<span>Use code: {offer.code}</span>
		</aside>
	);
}

export default OfferBanner;
