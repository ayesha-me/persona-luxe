def get_recommendations(season):
    palettes = {
        "Spring": {
            "title": "Warm & Bright (Spring)",
            "desc": "Your skin has golden undertones that radiate energy and warmth.",
            "style_tip": "Focus on high-saturation colors. Opt for Cream or Ivory instead of stark White to keep your glow.",
            "pro_tip": "You shine in youthful, light, and confident styles — avoid heavy or overly dramatic dark tones.",
            "wardrobe": ["Camel Trench Coat", "Coral Silk Blouse", "Gold Minimalist Jewelry", "Aqua Accessories"],
            "colors": ["#FF7F50", "#FFD700", "#40E0D0", "#98FB98", "#FF69B4"],
            "names": ["Coral", "Gold", "Turquoise", "Leaf Green", "Bright Pink"]
        },
        "Summer": {
            "title": "Cool & Soft (Summer)",
            "desc": "You have a gentle, elegant presence with cool, blue-based undertones.",
            "style_tip": "Muted, 'dusty' tones are your power colors. Avoid harsh neons and deep blacks.",
            "pro_tip": "Monochromatic outfits in varying shades of blue or grey look incredibly high-end on you.",
            "wardrobe": ["Slate Grey Blazer", "Lavender Knitwear", "Silver Earrings", "Rose-Taupe Trousers"],
            "colors": ["#9370DB", "#778899", "#B0C4DE", "#FFB6C1", "#E0FFFF"],
            "names": ["Lavender", "Slate", "Sky Blue", "Soft Rose", "Mint"]
        },
        "Autumn": {
            "title": "Warm & Earthy (Autumn)",
            "desc": "You have a rich, grounded glow. Your skin thrives next to colors found in nature.",
            "style_tip": "Embrace rich textures like suede and leather in earthy shades like Olive and Rust.",
            "pro_tip": "Avoid icy pastels; they can make your skin appear tired. Stick to the richness of the forest and harvest.",
            "wardrobe": ["Olive Field Jacket", "Mustard Silk Scarf", "Bronze Timepiece", "Terracotta Boots"],
            "colors": ["#8B4513", "#556B2F", "#D2691E", "#B8860B", "#A52A2A"],
            "names": ["Saddle Brown", "Olive", "Spice", "Mustard", "Deep Red"]
        },
        "Winter": {
            "title": "Cool & Bold (Winter)",
            "desc": "You have a striking, high-contrast look that demands bold, clear colors.",
            "style_tip": "You are the only season that can truly master stark Black and crisp White.",
            "pro_tip": "Jewel tones like Emerald and Royal Blue create a 'Halo' effect around your face.",
            "wardrobe": ["Jet Black Coat", "Royal Blue Evening Wear", "Stark White Shirt", "Emerald Accessories"],
            "colors": ["#0000FF", "#008080", "#C71585", "#1A1A1A", "#FFFFFF"],
            "names": ["Royal Blue", "Teal", "Fuchsia", "Jet Black", "Pure White"]
        }
    }
    return palettes.get(season, palettes["Spring"])