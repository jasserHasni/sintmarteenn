import os
import re

TARGETS = {
    "index.html": {
        "carousel_id": "homepageCarousel",
        "slides": [
            {
                "title": "Sint Maarten Magazine",
                "image": "/img/cms/ki.jpg",
                "link": "content/9-resorts",
                "subtitle": "Discover the ultimate friendly island luxury resort guide"
            },
            {
                "title": "Belmond La Samanna",
                "image": "/img/cms/kjm.jpg",
                "link": "https://www.belmond.com/hotels/caribbean/st-martin/belmond-la-samanna/",
                "subtitle": "Perched beside a spectacular private beach in the French West Indies"
            },
            {
                "title": "Casino Royale",
                "image": "/img/cms/e2.jpg",
                "link": "https://playmaho.com/",
                "subtitle": "St. Maarten's largest and most exciting gaming experience"
            },
            {
                "title": "Ocean82",
                "image": "https://shoppingmagazine.tn/img/cms/lm4.jpg",
                "link": "https://ocean-82.tumblr.com/",
                "subtitle": "French cuisine overlooking the stunning bay of Grand Case"
            },
            {
                "title": "Diamonds International",
                "image": "/img/cms/Safi%20Kilima%20Tanzanite.jpg",
                "link": "https://www.diamondsinternational.com",
                "subtitle": "World-class fine tanzanite, diamonds, and luxury duty-free shopping"
            },
            {
                "title": "Roland Richardson Gallery",
                "image": "/img/cms/ROLAND%20RICHARDSONg.jpg",
                "link": "https://roland-richardson.tumblr.com/",
                "subtitle": "Impressionist masterpieces of St. Martin by Sir Roland Richardson"
            }
        ]
    },
    "10-night-life.html": {
        "carousel_id": "nightlifeCarousel",
        "slides": [
            {
                "title": "Casino Royale",
                "image": "/img/cms/e2.jpg",
                "link": "https://playmaho.com/",
                "subtitle": "The largest gaming emporium in St. Maarten"
            },
            {
                "title": "Diamond Casino",
                "image": "/img/cms/e3.jpg",
                "link": "http://diamondcasinosxm.com/",
                "subtitle": "Double points on slots on Sundays in Cole Bay"
            },
            {
                "title": "Hollywood Casino",
                "image": "/img/cms/e1.jpg",
                "link": "http://www.hollywoodcasino.info/index.php",
                "subtitle": "St.Maarten's Favorite Boutique Casino in Pelican Key"
            },
            {
                "title": "THE RED PIANO",
                "image": "https://shoppingmagazine.tn/img/cms/lm8.jpg",
                "link": "https://theredpianosxm.tumblr.com/",
                "subtitle": "St. Maarten's most famous nightlife and live music location"
            }
        ]
    },
    "8-estate-villas.html": {
        "carousel_id": "villasCarousel",
        "slides": [
            {
                "title": "CARIMO - Kiwi",
                "image": "/img/cms/unnamed%20(3).jpg",
                "link": "https://carimo-sxm.tumblr.com/",
                "subtitle": "Spacious and elegant three-bedroom villa overlooking the Caribbean Sea"
            },
            {
                "title": "CARIMO - Plum Bay",
                "image": "/img/cms/unnamed%20(2).jpg",
                "link": "https://carimo-sxm.tumblr.com/",
                "subtitle": "Beachfront pool villa in Terres-Basses, St. Martin"
            },
            {
                "title": "CARIMO - Just in Paradise",
                "image": "/img/cms/unnamed%20(1).jpg",
                "link": "https://carimo-sxm.tumblr.com/",
                "subtitle": "Sweeping beachfront and pool views of Long Bay Beach"
            },
            {
                "title": "Indigo Green - Villa Area Pool",
                "image": "/img/cms/nb1.jpg",
                "link": "http://www.indigogreen.sx/en/",
                "subtitle": "Stunning eco-luxury residential area pool"
            },
            {
                "title": "Indigo Green - Central Pool",
                "image": "/img/cms/nb2.jpg",
                "link": "http://www.indigogreen.sx/en/",
                "subtitle": "Eco-friendly ocean view properties and central pool"
            },
            {
                "title": "Indigo Green - Condominium Area Pool",
                "image": "/img/cms/nb3.jpg",
                "link": "http://www.indigogreen.sx/en/",
                "subtitle": "Beautiful condominium living in St. Maarten"
            }
        ]
    },
    "6-food-drinks.html": {
        "carousel_id": "foodDrinksCarousel",
        "slides": [
            {
                "title": "Ocean82",
                "image": "https://shoppingmagazine.tn/img/cms/lm4.jpg",
                "link": "https://ocean-82.tumblr.com/",
                "subtitle": "French cuisine overlooking the stunning bay of Grand Case"
            },
            {
                "title": "Le Pressoir",
                "image": "/img/cms/LE%20PRESSOIR.jpg",
                "link": "http://lepressoirsxm.com",
                "subtitle": "The ultimate culinary inspiration in Grand Case"
            },
            {
                "title": "Barranco",
                "image": "/img/cms/BARRANCO.jpg",
                "link": "https://www.facebook.com/barrancograndcase/",
                "subtitle": "Chic seaside dining experience"
            },
            {
                "title": "Rainbow Cafe",
                "image": "/img/cms/RAINBOW.jpg",
                "link": "https://rainbowcafe.fr",
                "subtitle": "Stunning beach club views in Grand Case"
            },
            {
                "title": "KKÔ Beach",
                "image": "/img/cms/KKO%CC%82%20Beach.jpg",
                "link": "https://kkobeach.com/",
                "subtitle": "Feet in the sand and a cocktail in your hand at Orient Bay"
            },
            {
                "title": "Avantika",
                "image": "/img/cms/AVANTIKA.jpg",
                "link": "http://www.avantikasxm.com/",
                "subtitle": "St. Maarten's premier Thai dining experience"
            }
        ]
    },
    "11-watches-jewelry-more.html": {
        "carousel_id": "watchesCarousel",
        "slides": [
            {
                "title": "Diamonds International",
                "image": "/img/cms/Safi%20Kilima%20Tanzanite.jpg",
                "link": "https://www.diamondsinternational.com",
                "subtitle": "Safi Kilima Tanzanite and premium fine jewelry"
            },
            {
                "title": "Shiva's",
                "image": "/img/cms/SHIVAS.jpg",
                "link": "https://www.shivasjewelers.com",
                "subtitle": "Respected fine jeweler in Aruba & St. Maarten"
            },
            {
                "title": "Jewels by Love",
                "image": "/img/cms/JEWELS%20BY%20LOVE.jpg",
                "link": "http://www.jewelsbylove.com",
                "subtitle": "Designers of exquisite high-end in-house jewelry"
            },
            {
                "title": "Ballerina",
                "image": "/img/cms/BALLERINA.jpg",
                "link": "https://www.ballerina-jewelers.com",
                "subtitle": "Finest variety of watches selected from all over the world"
            },
            {
                "title": "Breguet",
                "image": "/img/cms/BREGUET.jpg",
                "link": "https://www.breguet.com/en",
                "subtitle": "High End Swiss Luxury Watches since 1775"
            },
            {
                "title": "BSBrothers",
                "image": "/img/cms/11.jpg",
                "link": "https://bsbrothers.com",
                "subtitle": "An Icon of Luxury and Elegance"
            },
            {
                "title": "Little Europe",
                "image": "/img/cms/LITTLE%20EUROPE.jpg",
                "link": "https://www.littleeurope.com",
                "subtitle": "Redefining luxury throughout the Caribbean region"
            }
        ]
    },
    "12-art.html": {
        "carousel_id": "artCarousel",
        "slides": [
            {
                "title": "Roland Richardson - Explosion of Color",
                "image": "/img/cms/ROLAND%20RICHARDSONg.jpg",
                "link": "https://roland-richardson.tumblr.com/",
                "subtitle": "An Explosion of Color by St. Martin's celebrated impressionist painter"
            },
            {
                "title": "Roland Richardson - Island Treasures",
                "image": "/img/cms/ROLAND%20RICHARDSONm.jpg",
                "link": "https://roland-richardson.tumblr.com/",
                "subtitle": "Discover the beautiful fine art legacy of St. Martin"
            },
            {
                "title": "Roland Richardson - Creole House",
                "image": "/img/cms/ROLAND%20RICHARDSONd.jpg",
                "link": "https://roland-richardson.tumblr.com/",
                "subtitle": "Reminiscent of French West Indian historic architectural charm"
            }
        ]
    },
    "7-health-beauty.html": {
        "carousel_id": "healthBeautyCarousel",
        "slides": [
            {
                "title": "Frangipani Spa",
                "image": "/img/cms/lp.jpg",
                "link": "https://queensaba.com/frangipani-spa/",
                "subtitle": "The premier luxury wellness oasis on Saba"
            },
            {
                "title": "Orsana Center",
                "image": "https://saintbarthmagazine.com/img/cms/az2.jpg",
                "link": "https://orsanasxm.tumblr.com",
                "subtitle": "Rejuvenating therapies and holistic healthcare"
            },
            {
                "title": "Secrets Resorts Spa",
                "image": "https://saintbarthmagazine.com/img/cms/az.jpg",
                "link": "https://www.secretsresorts.com/en_us/resorts/st-martin/st-martin/world-class-spa",
                "subtitle": "World-class spa experience on the French side of St. Martin"
            }
        ]
    }
}

def generate_carousel_html(config):
    carousel_id = config["carousel_id"]
    slides = config["slides"]
    
    # 1. Generate indicators
    indicators_html = []
    for i in range(len(slides)):
        active_class = ' class="active"' if i == 0 else ''
        indicators_html.append(f'<li data-target="#{carousel_id}" data-slide-to="{i}"{active_class}></li>')
    indicators_str = "\n                ".join(indicators_html)
    
    # 2. Generate items
    items_html = []
    for i, slide in enumerate(slides):
        active_class = " active" if i == 0 else ""
        item_str = f"""                <div class="carousel-item{active_class}">
                    <a href="{slide['link']}" target="_blank">
                        <img class="d-block w-100" src="{slide['image']}" alt="{slide['title']}" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">{slide['title']}</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">{slide['subtitle']}</p>
                        </div>
                    </a>
                </div>"""
        items_html.append(item_str)
    items_str = "\n".join(items_html)
    
    carousel_template = f"""<!-- begin module:ps_imageslider/views/templates/hook/slider.tpl -->
<!-- begin /var/www/sintmaartenmagazine/data/www/sintmaartenmagazine.com/themes/bizkick/modules/ps_imageslider/views/templates/hook/slider.tpl -->
    <div class="image-slider-block">
        <div id="{carousel_id}" class="carousel slide" data-ride="carousel" data-interval="5000" data-wrap="true" data-pause="hover">
            <ol class="carousel-indicators">
                {indicators_str}
            </ol>
            <div class="carousel-inner">
{items_str}
            </div>
            <a class="carousel-control-prev" href="#{carousel_id}" role="button" data-slide="prev" style="width: 5%; z-index: 10;">
                <span class="carousel-control-prev-icon" aria-hidden="true" style="width: 30px; height: 30px; background-size: 100%, 100%;"></span>
                <span class="sr-only">Previous</span>
            </a>
            <a class="carousel-control-next" href="#{carousel_id}" role="button" data-slide="next" style="width: 5%; z-index: 10;">
                <span class="carousel-control-next-icon" aria-hidden="true" style="width: 30px; height: 30px; background-size: 100%, 100%;"></span>
                <span class="sr-only">Next</span>
            </a>
        </div>
    </div>
<!-- end /var/www/sintmaartenmagazine/data/www/sintmaartenmagazine.com/themes/bizkick/modules/ps_imageslider/views/templates/hook/slider.tpl -->
<!-- end module:ps_imageslider/views/templates/hook/slider.tpl -->"""
    return carousel_template

def process_file(filepath, config):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Generate custom carousel
    custom_carousel_html = generate_carousel_html(config)
    
    # Regex to find the first slider block in the file
    pattern = r"<!-- begin module:ps_imageslider/views/templates/hook/slider\.tpl -->.*?<!-- end module:ps_imageslider/views/templates/hook/slider\.tpl -->"
    matches = list(re.finditer(pattern, content, re.DOTALL))
    
    if not matches:
        print(f"WARNING: Slider block not found in {os.path.basename(filepath)}")
        return False
    
    new_parts = []
    last_idx = 0
    for i, match in enumerate(matches):
        start, end = match.span()
        new_parts.append(content[last_idx:start])
        if i == 0:
            new_parts.append(custom_carousel_html)
        else:
            new_parts.append("")  # Empty secondary sliders
        last_idx = end
    new_parts.append(content[last_idx:])
    
    updated_content = "".join(new_parts)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(updated_content)
    
    return True

def run():
    base_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"
    count = 0
    for filename, config in TARGETS.items():
        if filename == "index.html":
            filepath = os.path.join(base_dir, filename)
        else:
            filepath = os.path.join(base_dir, "content", filename)
            
        if os.path.exists(filepath):
            if process_file(filepath, config):
                print(f"Successfully applied custom slider to: {filename}")
                count += 1
        else:
            print(f"ERROR: File not found {filepath}")
    print(f"\nCompleted custom slider injection on {count} files!")

if __name__ == "__main__":
    run()
