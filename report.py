def summary(orders):
    if not orders:
        return "orders=0 revenue=0.00 avg=0.00"
    t = 0
    for o in orders:
        t = t + o.get("total", 0)
    avg = t / len(orders)
    return "orders=%d revenue=%.2f avg=%.2f" % (len(orders), t, avg)
