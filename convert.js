const fs = require('fs');

const htmlContent = `
<div class="subcategory-title">Hot Beverages - Tea</div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Plain Black</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹30<br>Healthy: ₹60</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Just Tea</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹45<br>Healthy: ₹75</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Quiet Green</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹50<br>Healthy: ₹110</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">The Elachi Fix</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹60<br>Healthy: ₹90</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Whispers of Ginger</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹62<br>Healthy: ₹92</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">A Cup of Raaga</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹65<br>Healthy: ₹95</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Limelight</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹50<br>Healthy: ₹80</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Kashmiri Kahwa Tea</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹50(N) ₹80(S)<br>Healthy: ₹80(N) ₹120(S)</span></div></div>

<div class="subcategory-title">Coffee</div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Dark Matter</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹40<br>Healthy: ₹70</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">The Everyday Ritual</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹50<br>Healthy: ₹80</span></div></div>

<div class="subcategory-title">Hot Chocolate</div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">The Writer's Block</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹180</span></div></div>

<div class="subcategory-title" style="margin-top:40px;">Cold Beverages - Mojitos</div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">The Fresh Fix</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹160 - ₹180</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Golden Zest</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹160 - ₹180</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Strawberry Breeze</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹160 - ₹180</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Midnight Mojito</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹160 - ₹180</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">The Red Pour</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹160 - ₹180</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Peach Drift</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹160 - ₹180</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Sour Breeze</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹160 - ₹180</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Litchi Daydream</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹160 - ₹180</span></div></div>

<div class="subcategory-title">Lime</div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Pulp Fiction</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹45<br>Healthy: ₹105</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Mint To Be</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹55<br>Healthy: ₹115</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">The Wake-Up Call</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹50<br>Healthy: ₹110</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Spark Plug</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹60<br>Healthy: ₹120</span></div></div>

<div class="subcategory-title">Cold Coffee</div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Plot Twist</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹150<br>Healthy: ₹180</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Delicate Damage</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹170<br>Healthy: ₹200</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Smooth Criminal</h3><div class="menu-item-dots"></div><span class="menu-item-price">Normal: ₹180<br>Healthy: ₹210</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Identity Crisis<em style="font-weight:normal; font-size:14px; color:#5c5346;">(Mocha frappe)</em></h3><div class="menu-item-dots"></div><span class="menu-item-price">₹170</span></div></div>

<div class="subcategory-title">Milkshakes & Others</div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Biscoff Indulgence</h3><div class="menu-item-dots"></div><span class="menu-item-price">Classic: ₹250<br>Strawberry Twist: ₹280</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">The White Wave</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹165</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">The Pink Pour</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹170</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Mango Flow</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹175</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Golden Hour Shake</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹170</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Cocoa Flow</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹180</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Tender Coconut Calm</h3><div class="menu-item-dots"></div><span class="menu-item-price">₹170</span></div></div>
<div class="menu-card-item"><div class="menu-item-header"><h3 class="menu-item-name">Kombucha</h3><div class="menu-item-dots"></div><span class="menu-item-price">All flavors: ₹149</span></div></div>
`;

let fullHtml = fs.readFileSync('index.html', 'utf-8');

const startMarker = '                            <div class="menu-card-list">';
const endMarker = '                        </div>\n                    </section>';

if (!fullHtml.includes('<h3 class="menu-item-name">Hot Beverages')) {
    console.log("Already converted");
    process.exit(0);
}

const secStart = fullHtml.indexOf('<section id="beverages"');
const listStart = fullHtml.indexOf(startMarker, secStart) + startMarker.length;
const listEnd = fullHtml.indexOf('                            </div>\n                        </div>\n                    </section>', listStart);

if (listEnd === -1) {
    console.log("Could not find end marker");
    process.exit(1);
}

const newHtml = fullHtml.substring(0, listStart) + "\n" + htmlContent + "\n" + fullHtml.substring(listEnd);

fs.writeFileSync('index.html', newHtml, 'utf-8');
console.log("SUCCESS");
