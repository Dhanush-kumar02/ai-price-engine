def get_best_price(results):
    if not results:
        return None

    best = min(results, key=lambda x: x["price"])
    return best