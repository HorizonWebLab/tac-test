import os

html = """
                    <!-- Bites Section -->
                    <section id="bites" class="menu-section">
                        <h2 class="section-title">Bites <span class="line"></span></h2>
                        <div class="text-menu-list">
                            <div class="text-menu-item">
                                <h3 class="food-title">No Story Fries</h3>
                                <div class="food-subtitle">(French fries)</div>
                                <p class="food-desc">No twist, no turn. Just really good fries.</p>
                                <span class="price">Normal: 140 | Air Fried: 170</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Masala Mood Fries</h3>
                                <div class="food-subtitle">(Masala fries)</div>
                                <p class="food-desc">Not too calm, not too loud. Just the right kind of spicy chaos.</p>
                                <span class="price">Normal: 160 | Air Fried: 190</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Melt Bites</h3>
                                <div class="food-subtitle">(Potato cheese balls, 10 nos)</div>
                                <p class="food-desc">Small, crisp potato bites filled with flowing cheese — light crunch, heavy comfort.</p>
                                <span class="price">Normal: 170 | Air Fried: 200</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Chicken Comets</h3>
                                <div class="food-subtitle">(Chicken cheese balls, 10 nos)</div>
                                <p class="food-desc">Hot, golden, and gone in seconds — cheesy chicken chaos in every bite.</p>
                                <span class="price">Normal: 175 | Air Fried: 205</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Crisp Cuts</h3>
                                <div class="food-subtitle">(Chicken strips, 5 nos)</div>
                                <p class="food-desc">Clean cuts, loud crunch, tender inside — simple, sharp, satisfying.</p>
                                <span class="price">Normal: 200 | Air Fried: 230</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Nug Life</h3>
                                <div class="food-subtitle">(Chicken nuggets, 7 nos)</div>
                                <p class="food-desc">No plans, no control, just crispy, juicy nuggets disappearing one by one.</p>
                                <span class="price">Normal: 170 | Air Fried: 200</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Garlic Scene</h3>
                                <div class="food-subtitle">(Chicken garlic finger, 7 nos)</div>
                                <p class="food-desc">Enters strong, leaves a mark — crispy chicken with serious garlic energy.</p>
                                <span class="price">Normal: 180 | Air Fried: 210</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Deep Fry Drama</h3>
                                <div class="food-subtitle">(Broasted chicken)</div>
                                <p class="food-desc">Crispy outside, juicy chaos inside, no subtlety, no regrets.</p>
                                <span class="price">2 pcs (Normal: 240 / Air Fried: 270) | 4 pcs (Normal: 460 / Air Fried: 490) | 6 pcs (Normal: 680 / Air Fried: 710)</span>
                            </div>
                        </div>
                    </section>

                    <!-- Chicken Wings Section -->
                    <section id="wings" class="menu-section">
                        <h2 class="section-title">Chicken Wings <span class="line"></span></h2>
                        <div class="text-menu-list">
                            <div class="text-menu-item">
                                <h3 class="food-title">The Crunch Act</h3>
                                <div class="food-subtitle">(Hot and crispy chicken wings, 5 nos)</div>
                                <p class="food-desc">A loud, satisfying performance of crisp and flavour. Each wing hits with a perfect crackle, followed by tender, juicy notes that linger.</p>
                                <span class="price">Normal: 220 | Air Fried: 250</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Wing it Right</h3>
                                <div class="food-subtitle">(Honey glazed chicken wings, 5 nos)</div>
                                <p class="food-desc">Golden, crispy wings brushed with a glossy honey glaze that balances sweet and savoury in perfect concoction.</p>
                                <span class="price">Normal: 280 | Air Fried: 310</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Cheesy Performance Wings</h3>
                                <div class="food-subtitle">(Cheese infused chicken wings, 5 nos)</div>
                                <p class="food-desc">The show doesn't end here. Crispy wings loaded with melted cheese that keeps pulling you back for more. Sticky fingers, happy soul.</p>
                                <span class="price">Normal: 320 | Air Fried: 350</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Golden Rival Strips</h3>
                                <div class="food-subtitle">(Honey glazed chicken strips)</div>
                                <p class="food-desc">Crispy chicken strips glazed in that same irresistible honey magic. Sweet, sticky, and dangerously addictive. Built to rival the wings, these come in cleaner, meatier bites... less mess, more control, but just as hard to resist.</p>
                                <span class="price">270</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Sweet Heat Riot</h3>
                                <div class="food-subtitle">(Honey chilli potato)</div>
                                <p class="food-desc">Crispy golden bites tossed in a glossy honey-chilli glaze, where sweetness meets a playful kick of heat.</p>
                                <span class="price">Vegetable: 180 | Chicken: 240</span>
                            </div>
                        </div>
                    </section>
                    
                    <!-- Burgers Section -->
                    <section id="burgers" class="menu-section">
                        <h2 class="section-title">Burgers <span class="line"></span></h2>
                        <div class="text-menu-list">
                            <div class="text-menu-item">
                                <h3 class="food-title">The Green Scene</h3>
                                <div class="food-subtitle">(Veg burger)</div>
                                <p class="food-desc">All the right layers; fresh, crunchy, and quietly satisfying.</p>
                                <span class="price">160</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Bun Intended</h3>
                                <div class="food-subtitle">(Chicken cheese burger)</div>
                                <p class="food-desc">Crispy chicken tucked into soft buns with cheese.</p>
                                <span class="price">190</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Method Burger</h3>
                                <div class="food-subtitle">(TAC Special Chicken Burger)</div>
                                <p class="food-desc">Made in-house with minced chicken and a whole egg, juicy, hearty, and a little dramatic.</p>
                                <span class="price">260</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Smash Scene</h3>
                                <div class="food-subtitle">(Smashed Chicken Burger)</div>
                                <p class="food-desc">Pressed, seared, and unapologetically bold.</p>
                                <span class="price">Single Patty: 280 | Double Patty: 380</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Beefed Up Act</h3>
                                <div class="food-subtitle">(Smashed Beef Burger)</div>
                                <p class="food-desc">Big, bold, and fully committed to the role.</p>
                                <span class="price">Single Patty: 380 | Double Patty: 460</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Jam Session</h3>
                                <div class="food-subtitle">(Beef Bacon Jam with Smashed Beef Burger)</div>
                                <p class="food-desc">Sweet smoky beef bacon jam and a perfect smash come together.</p>
                                <span class="price">480</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The 3/6 Act Structure</h3>
                                <div class="food-subtitle">(Mini Burgers)</div>
                                <p class="food-desc">Soft buns holding your choice of a hearty veg or juicy chicken patty.</p>
                                <span class="price">3 nos (Veg: 165 | Chkn: 180) | 6 nos (Veg: 320 | Chkn: 350)</span>
                            </div>
                        </div>
                    </section>

                    <!-- Sandwiches Section -->
                    <section id="sandwiches" class="menu-section">
                        <h2 class="section-title">Sandwiches <span class="line"></span></h2>
                        <div class="text-menu-list">
                            <div class="text-menu-item">
                                <h3 class="food-title">The Usual Stack</h3>
                                <div class="food-subtitle">(Chicken sandwich)</div>
                                <p class="food-desc">You've had it before, you'll want it again. Crispy, warm, reliable.</p>
                                <span class="price">180</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Garden Stack</h3>
                                <div class="food-subtitle">(Veg sandwich)</div>
                                <p class="food-desc">Fresh, crunchy layers tucked into soft bread. Clean, simple, and easy on the mood.</p>
                                <span class="price">150 (Add paneer: 200)</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Breadwinner</h3>
                                <div class="food-subtitle">(Cheesy beef sandwich)</div>
                                <p class="food-desc">Big on beef, heavy on cheese, and somehow holding everything together. Feeds you better than most relationships do.</p>
                                <span class="price">230</span>
                            </div>
                        </div>
                    </section>

                    <!-- Loaded Fries Section -->
                    <section id="fries" class="menu-section">
                        <h2 class="section-title">Loaded Fries <span class="line"></span></h2>
                        <div class="text-menu-list">
                            <div class="text-menu-item">
                                <h3 class="food-title">The Veg Heap</h3>
                                <div class="food-subtitle">(Veg loaded fries)</div>
                                <p class="food-desc">A generous pile of fries loaded with creamy, crunchy, saucy goodness.</p>
                                <span class="price">180 (Paneer add on: 50)</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Chicken Overload</h3>
                                <div class="food-subtitle">(Chicken loaded fries)</div>
                                <p class="food-desc">Golden fries stacked with juicy chicken and layers of saucy goodness.</p>
                                <span class="price">240</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Beef Overload</h3>
                                <div class="food-subtitle">(Beef loaded fries)</div>
                                <p class="food-desc">Fries stacked high with juicy beef and indulgent sauce.</p>
                                <span class="price">280</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Meat Meet Overload</h3>
                                <div class="food-subtitle">(Chicken+Beef loaded fries)</div>
                                <p class="food-desc">Chicken meets beef over a bed of golden fries.</p>
                                <span class="price">300</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Melt Overload</h3>
                                <div class="food-subtitle">(Mac & cheese loaded fries, veg)</div>
                                <p class="food-desc">A full pour of creamy mac and cheese over golden fries.</p>
                                <span class="price">300</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Full Comfort Crash</h3>
                                <div class="food-subtitle">(Mac & Cheese loaded fries, chicken)</div>
                                <p class="food-desc">Cheesy mac, loaded fries, and tender chicken.</p>
                                <span class="price">335</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Beefed Up Comfort</h3>
                                <div class="food-subtitle">(Mac & cheese beef loaded fries)</div>
                                <p class="food-desc">Mac and cheese meets loaded fries, finished with rich, savoury beef.</p>
                                <span class="price">365</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Loaded to the Core</h3>
                                <div class="food-subtitle">(Mac & cheese, chicken & beef loaded fries)</div>
                                <p class="food-desc">Fries stacked with mac, chicken, beef, and melt.</p>
                                <span class="price">400</span>
                            </div>
                        </div>
                    </section>

                    <!-- Momos Section -->
                    <section id="momos" class="menu-section">
                        <h2 class="section-title">Momos <span class="line"></span></h2>
                        <div class="text-menu-list">
                            <div class="text-menu-item">
                                <h3 class="food-title">The Green Harmony</h3>
                                <div class="food-subtitle">(Veg momos)</div>
                                <p class="food-desc">Delicate folds of dough cradling a garden of flavours, gently steamed to perfection.</p>
                                <span class="price">Steamed: 100 | Fried: 130</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Paneer Soliloquy</h3>
                                <div class="food-subtitle">(Paneer momos)</div>
                                <p class="food-desc">Soft paneer wrapped in delicate dough, mildly spiced embrace.</p>
                                <span class="price">Steamed: 170 | Fried: 200</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Backstage Chicken Bites</h3>
                                <div class="food-subtitle">(Chicken momos)</div>
                                <p class="food-desc">Perfectly wrapped parcels of spiced chicken, where texture and flavour come together in harmony.</p>
                                <span class="price">Steamed: 125 | Fried: 155</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Flames of the Fold</h3>
                                <div class="food-subtitle">(Spicy chicken momos)</div>
                                <p class="food-desc">A fiery composition that unfolds with bold heat and layered spiced chicken.</p>
                                <span class="price">Steamed: 135 | Fried: 165</span>
                            </div>
                        </div>
                    </section>

                    <!-- Pasta Section -->
                    <section id="pasta" class="menu-section">
                        <h2 class="section-title">Pasta <span class="line"></span></h2>
                        <div class="text-menu-list">
                            <div class="text-menu-item">
                                <h3 class="food-title">Pasta La Vista</h3>
                                <div class="food-subtitle">(White cheese sauce pasta)</div>
                                <p class="food-desc">Where sweet, slow-cooked onions melt into a sea of cheese. Warm, deep, and gently lingering, finished with chicken and vegetable</p>
                                <span class="price">Vegetable: 220 | Chicken: 270</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The Rosé Reverie</h3>
                                <div class="food-subtitle">(Tomato base pasta)</div>
                                <p class="food-desc">A dreamy balance of sweet tomato and soft cream. Warm, mellow, and gently lingering.</p>
                                <span class="price">Vegetable: 200 | Chicken: 250</span>
                            </div>
                        </div>
                    </section>
                    
                    <!-- Wraps & Potato Wedges & Maggi Section -->
                    <section id="misc" class="menu-section">
                        <h2 class="section-title">Wraps, Wedges & Maggi <span class="line"></span></h2>
                        <div class="text-menu-list">
                            <div class="text-menu-item">
                                <h3 class="food-title">Lets wrap it up</h3>
                                <div class="food-subtitle">(Tortilla wraps)</div>
                                <p class="food-desc">All the good stuff, rolled into one.</p>
                                <span class="price">Chicken: 200 | Paneer: 200 | Beef: 240</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Cornfall Melt</h3>
                                <div class="food-subtitle">(Potato wedge in cheese & corn sauce)</div>
                                <p class="food-desc">A slow fall of cheese and corn over crisp potato wedges.</p>
                                <span class="price">230</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Blush & Crunch</h3>
                                <div class="food-subtitle">(Potato wedge in mayo and tomato mix sauce)</div>
                                <p class="food-desc">A rosy coat of cream and tang over crisp wedges.</p>
                                <span class="price">220</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">The OG Comfort Bowl</h3>
                                <div class="food-subtitle">(Plain old Maggi)</div>
                                <p class="food-desc">No overthinking, no drama.</p>
                                <span class="price">80</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Cheesy Maggi-nificent Mood</h3>
                                <div class="food-subtitle">(Cheese Maggi)</div>
                                <p class="food-desc">A gooey upgrade to your comfort classic.</p>
                                <span class="price">140</span>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">K-Drama Noodles</h3>
                                <div class="food-subtitle">(Korean style Maggi)</div>
                                <p class="food-desc">Where instant Maggi meets full-blown K-drama energy.</p>
                                <span class="price">Egg: 180 | Chicken: 260</span>
                            </div>
                        </div>
                    </section>

                    <!-- Beverages Section -->
                    <section id="beverages" class="menu-section">
                        <h2 class="section-title">Beverages <span class="line"></span></h2>
                        <div class="text-menu-list">
                            <div class="text-menu-item">
                                <h3 class="food-title">Hot Beverages</h3>
                                <div class="food-subtitle">(Tea & Coffee)</div>
                                <p class="food-desc">
                                    <strong>Tea (Normal/Healthy):</strong><br>
                                    Plain Black: 30 / 60<br>
                                    Just Tea: 45 / 75<br>
                                    Quiet Green: 50 / 110<br>
                                    The Elachi Fix: 60 / 90<br>
                                    Whispers of Ginger: 62 / 92<br>
                                    A Cup of Raaga: 65 / 95<br>
                                    Limelight: 50 / 80<br>
                                    Kashmiri Kahwa Tea: 50 (N) 80 (S) / 80 (N) 120 (S)<br><br>
                                    <strong>Coffee (Normal/Healthy):</strong><br>
                                    Dark Matter: 40 / 70<br>
                                    The Everyday Ritual: 50 / 80<br><br>
                                    <strong>The Writer's Block (Hot Chocolate):</strong> 180
                                </p>
                            </div>
                            <div class="text-menu-item">
                                <h3 class="food-title">Cold Beverages</h3>
                                <div class="food-subtitle">(Mojitos, Lime, Cold Coffee, Shakes)</div>
                                <p class="food-desc">
                                    <strong>Mojitos (160 - 180):</strong> The Fresh Fix, Golden Zest, Strawberry Breeze, Midnight Mojito, The Red Pour, Peach Drift, Sour Breeze, Litchi Daydream<br><br>
                                    <strong>Lime (Normal/Healthy):</strong><br>
                                    Pulp Fiction: 45 / 105<br>
                                    Mint To Be: 55 / 115<br>
                                    The Wake-Up Call: 50 / 110<br>
                                    Spark Plug: 60 / 120<br><br>
                                    <strong>Cold Coffee (Normal/Healthy):</strong><br>
                                    Plot Twist: 150 / 180<br>
                                    Delicate Damage: 170 / 200<br>
                                    Smooth Criminal: 180 / 210<br>
                                    Identity Crisis (Mocha frappe): 170<br><br>
                                    <strong>Milkshakes:</strong><br>
                                    Biscoff Indulgence (Classic: 250, Strawberry Twist: 280)<br>
                                    The White Wave: 165<br>
                                    The Pink Pour: 170<br>
                                    Mango Flow: 175<br>
                                    Golden Hour Shake: 170<br>
                                    Cocoa Flow: 180<br>
                                    Tender Coconut Calm: 170<br><br>
                                    <strong>Kombucha:</strong> All flavors 149
                                </p>
                            </div>
                        </div>
                    </section>
"""

with open("scratch/menu_output.html", "w", encoding="utf-8") as f:
    f.write(html)
