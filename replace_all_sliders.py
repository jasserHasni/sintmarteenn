import os
import re

NEW_SLIDER = """<!-- begin module:ps_imageslider/views/templates/hook/slider.tpl -->
<!-- begin /var/www/sintmaartenmagazine/data/www/sintmaartenmagazine.com/themes/bizkick/modules/ps_imageslider/views/templates/hook/slider.tpl -->
    <div class="image-slider-block">
        <div id="resortsCarousel" class="carousel slide" data-ride="carousel" data-interval="5000" data-wrap="true" data-pause="hover">
            <ol class="carousel-indicators">
                <li data-target="#resortsCarousel" data-slide-to="0" class="active"></li>
                <li data-target="#resortsCarousel" data-slide-to="1"></li>
                <li data-target="#resortsCarousel" data-slide-to="2"></li>
                <li data-target="#resortsCarousel" data-slide-to="3"></li>
                <li data-target="#resortsCarousel" data-slide-to="4"></li>
                <li data-target="#resortsCarousel" data-slide-to="5"></li>
                <li data-target="#resortsCarousel" data-slide-to="6"></li>
                <li data-target="#resortsCarousel" data-slide-to="7"></li>
                <li data-target="#resortsCarousel" data-slide-to="8"></li>
            </ol>
            <div class="carousel-inner">
                <div class="carousel-item active">
                    <a href="https://www.belmond.com/hotels/caribbean/anguilla/belmond-cap-juluca/" target="_blank">
                        <img class="d-block w-100" src="/img/cms/ki.jpg" alt="Belmond Cap Juluca" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">Belmond Cap Juluca</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">The ultimate barefoot luxury escape</p>
                        </div>
                    </a>
                </div>
                <div class="carousel-item">
                    <a href="https://www.belmond.com/hotels/caribbean/st-martin/belmond-la-samanna/" target="_blank">
                        <img class="d-block w-100" src="/img/cms/kjm.jpg" alt="Belmond La Samanna" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">Belmond La Samanna</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">Perched beside a spectacular private beach in the French West Indies</p>
                        </div>
                    </a>
                </div>
                <div class="carousel-item">
                    <a href="https://en.la-plantation.com/" target="_blank">
                        <img class="d-block w-100" src="/img/cms/vc.jpg" alt="La Plantation" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">La Plantation</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">French West Indian Charm in the heart of Orient Bay</p>
                        </div>
                    </a>
                </div>
                <div class="carousel-item">
                    <a href="https://orientbeachhotel.com/" target="_blank">
                        <img class="d-block w-100" src="/img/cms/vc2.jpg" alt="Orient Beach Hotel" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">Orient Beach Hotel</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">Luxury hotel experience redefined on Orient Beach</p>
                        </div>
                    </a>
                </div>
                <div class="carousel-item">
                    <a href="http://www.oysterbaybeachresort.com" target="_blank">
                        <img class="d-block w-100" src="/img/cms/kjg.jpg" alt="Oyster Bay Beach Resort" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">Oyster Bay Beach Resort</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">Discover the "Pearl of the Caribbean"</p>
                        </div>
                    </a>
                </div>
                <div class="carousel-item">
                    <a href="https://queensaba.com/" target="_blank">
                        <img class="d-block w-100" src="/img/cms/rq.jpg" alt="Queen's Gardens Resort & Spa" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">Queen's Gardens Resort &amp; Spa</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">The most relaxing hideaway with gorgeous Saban views</p>
                        </div>
                    </a>
                </div>
                <div class="carousel-item">
                    <a href="https://www.secretsresorts.com/en_us/resorts/st-martin/st-martin" target="_blank">
                        <img class="d-block w-100" src="/img/cms/lk3.jpg" alt="Secrets Resorts & Spa" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">Secrets Resorts &amp; Spa</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">Discover the language of love on the French Side</p>
                        </div>
                    </a>
                </div>
                <div class="carousel-item">
                    <a href="https://www.sonesta.com/sx/maho-bay/sonesta-maho-beach-resort-casino-spa-st-maarten" target="_blank">
                        <img class="d-block w-100" src="/img/cms/lk2.jpg" alt="Sonesta Maho Beach Resort" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">Sonesta Maho Beach Resort</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">Enjoy the all-inclusive, fun-for-all-ages destination</p>
                        </div>
                    </a>
                </div>
                <div class="carousel-item">
                    <a href="https://www.themorganresort.com/" target="_blank">
                        <img class="d-block w-100" src="/img/cms/lk1.jpg" alt="The Morgan Resort Spa Village" style="width: 100%; max-height: 600px; object-fit: cover;">
                        <div class="carousel-caption" style="background: rgba(0,0,0,0.6); padding: 20px; border-radius: 8px; bottom: 40px;">
                            <h2 style="color: #fff; font-weight: 700; text-transform: uppercase; margin-bottom: 5px; font-family: 'Open Sans', sans-serif; font-size: 28px;">The Morgan Resort Spa Village</h2>
                            <p style="color: #eee; font-size: 16px; margin: 0; font-family: 'Open Sans', sans-serif;">Escape to absolute luxury and high-end pool suites</p>
                        </div>
                    </a>
                </div>
            </div>
            <a class="carousel-control-prev" href="#resortsCarousel" role="button" data-slide="prev" style="width: 5%; z-index: 10;">
                <span class="carousel-control-prev-icon" aria-hidden="true" style="width: 30px; height: 30px; background-size: 100%, 100%;"></span>
                <span class="sr-only">Previous</span>
            </a>
            <a class="carousel-control-next" href="#resortsCarousel" role="button" data-slide="next" style="width: 5%; z-index: 10;">
                <span class="carousel-control-next-icon" aria-hidden="true" style="width: 30px; height: 30px; background-size: 100%, 100%;"></span>
                <span class="sr-only">Next</span>
            </a>
        </div>
    </div>
<!-- end /var/www/sintmaartenmagazine/data/www/sintmaartenmagazine.com/themes/bizkick/modules/ps_imageslider/views/templates/hook/slider.tpl -->
<!-- end module:ps_imageslider/views/templates/hook/slider.tpl -->"""

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Regex matching the PrestaShop slider block
    pattern = r"<!-- begin module:ps_imageslider/views/templates/hook/slider\.tpl -->.*?<!-- end module:ps_imageslider/views/templates/hook/slider\.tpl -->"
    matches = list(re.finditer(pattern, content, re.DOTALL))
    
    if not matches:
        return False
    
    new_parts = []
    last_idx = 0
    for i, match in enumerate(matches):
        start, end = match.span()
        new_parts.append(content[last_idx:start])
        if i == 0:
            new_parts.append(NEW_SLIDER)
        else:
            new_parts.append("")  # Remove secondary duplicate sliders completely
        last_idx = end
    new_parts.append(content[last_idx:])
    
    updated_content = "".join(new_parts)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(updated_content)
    
    return True

def run():
    target_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"
    count = 0
    for root, dirs, files in os.walk(target_dir):
        for file in files:
            if file.endswith(".html"):
                filepath = os.path.join(root, file)
                if process_file(filepath):
                    print(f"Updated slider on: {file}")
                    count += 1
    print(f"\nSuccessfully replaced sliders in {count} HTML files!")

if __name__ == "__main__":
    run()
