def reconcile_inventory(inventory, aggregated_sales):
    results = []
    for product_id, data in inventory.items():
        total_sold = aggregated_sales.get(product_id, 0)
        current_stock = data["current_stock"]
        final_stock = current_stock - total_sold

        if final_stock < 0:
            final_stock = 0
        if final_stock == 0:
            stock_status = "OUT_OF_STOCK"
        elif final_stock <= 10:
            stock_status = "LOW_STOCK"
        else:
            stock_status = "AVAILABLE"

        total_sales_value = total_sold * data["unit_price"]
        results.append(
            {
                "product_id": product_id,
                "product_name": data["product_name"],
                "category": data["category"],
                "current_stock": current_stock,
                "total_sold_quantity": total_sold,
                "final_stock": final_stock,
                "stock_status": stock_status,
                "total_sales_value": total_sales_value,
            }
        )

    return results