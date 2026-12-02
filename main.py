import os

TEXT = """BANANA POUND CAKE: moist tender crumb, amber crust, toffee-banana aroma.
1 lb (454g) each: plain flour, butter, sugar, shelled eggs (8-9 large), peeled very ripe bananas; 2 tsp baking powder, 1/2 tsp salt, 1 tsp vanilla.
1 Heat oven 170C/340F; line two 900g loaf tins. Mash bananas till pourable.
2 Brown butter 4-5 min till nutty amber flecks; cool 15 min. Beat with sugar 3 min till pale, fluffy.
3 Beat in eggs one by one, then vanilla+banana. Fold in flour, baking powder, salt; rest batter 10 min.
4 Fill tins 2/3 full; bake 55-65 min till deep gold, springs back, skewer: moist crumbs, not wet batter. Cool 15 min, turn out.
Variations: A 100g toasted walnuts + cinnamon-brown-sugar swirl (2 tsp/50g). B 150g dark-chocolate chunks + 1 tsp espresso, demerara crunch (2 tbsp) on top.
Tips: Moist: stop folding when flour streaks vanish; overmixing toughens. Rise: room-temperature eggs/butter keep batter glossy, not curdled. Flavour: black-spotted sweet bananas; yellow fruit tastes starchy.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
