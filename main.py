import os

TEXT = """BANANA POUND CAKE: gold crackled crust, moist crumb, toffee-banana perfume.
1 lb (454g) each: plain flour, soft butter, light brown sugar, eggs (8-9 large), peeled very ripe bananas; 10g baking powder, 3g salt, 10g vanilla.
1 170C/340F, middle rack; line two 900g loaf tins, paper overhanging.
2 Fork-mash bananas mostly smooth, pea lumps left: moist pockets.
3 Beat butter+sugar 3-4 min, pale+fluffy. Eggs one by one, 30 sec each; curdled look smooths. Add vanilla+banana.
4 Fold in flour, baking powder, salt, scraping base, till streaks vanish.
5 Fill 2/3. Bake 55-65 min, oven shut 45 min, till gold, cracked, springy; skewer: moist crumbs, not wet batter. Cool 15 min, lift out, slice in 30.
Variations: A 100g toasted walnuts + 3g cinnamon, 30g demerara top: crunch. B 150g chocolate chunks + 3g espresso: fudgy pools.
Tips: Moist: stop when streak-free; overmixing toughens. Rise: room-temp eggs, fresh baking powder; cold eggs bake dense. Flavour: black-spotted bananas; yellow is starchy.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
