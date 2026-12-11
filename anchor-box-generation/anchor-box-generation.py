import numpy as np

def generate_anchors(feature_size: int, image_size: float, scales: list[float], aspect_ratios: list[float]) -> list[list[float]]:
    stride = image_size / feature_size
    
    # 1. Create grid centers (cx, cy)
    # shape: (feature_size,)
    shifts = (np.arange(feature_size) + 0.5) * stride
    
    # Create meshgrid for all centers
    # shape: (feature_size, feature_size)
    cx, cy = np.meshgrid(shifts, shifts)
    
    # Flatten to shape (feature_size * feature_size, 1)
    cx = cx.flatten()[:, np.newaxis]
    cy = cy.flatten()[:, np.newaxis]
    
    # 2. Precompute widths and heights
    # shape: (num_scales * num_ratios,)
    scales = np.array(scales)
    aspect_ratios = np.array(aspect_ratios)
    
    # Broadcasting to compute all combinations
    # shape: (num_scales * num_ratios,)
    w = (scales[:, np.newaxis] * np.sqrt(aspect_ratios)).flatten()
    h = (scales[:, np.newaxis] / np.sqrt(aspect_ratios)).flatten()
    
    # 3. Broadcast centers and dimensions together
    # cx shape: (num_centers, 1), w shape: (num_wh, ) -> result: (num_centers, num_wh)
    x1 = cx - w / 2
    y1 = cy - h / 2
    x2 = cx + w / 2
    y2 = cy + h / 2
    
    # 4. Stack and reshape
    # Stack along the last axis to get (num_centers, num_wh, 4)
    anchors = np.stack([x1, y1, x2, y2], axis=-1)
    
    # Flatten to (num_centers * num_wh, 4)
    anchors = anchors.reshape(-1, 4)
    
    return anchors.tolist()