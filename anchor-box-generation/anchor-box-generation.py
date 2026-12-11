def generate_anchors(feature_size: int, image_size: float, scales: list[float], aspect_ratios: list[float]) -> list[list[float]]:
    stride = image_size / feature_size
    
    # Precompute widths and heights for all scale/aspect_ratio combinations
    wh_pairs = [
        (s * (r ** 0.5), s / (r ** 0.5)) 
        for s in scales 
        for r in aspect_ratios
    ]
    
    anchors = []
    for i in range(feature_size):
        cy = (i + 0.5) * stride
        for j in range(feature_size):
            cx = (j + 0.5) * stride
            # List comprehension for the innermost loop
            anchors.extend([
                [cx - w/2, cy - h/2, cx + w/2, cy + h/2] 
                for w, h in wh_pairs
            ])
            
    return anchors