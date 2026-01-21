def enhancement_ratio(t1c, t1, mask):
    return (t1c[mask].mean() - t1[mask].mean()) / (t1[mask].mean() + 1e-8)

