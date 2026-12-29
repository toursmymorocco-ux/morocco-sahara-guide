import json, html, pathlib, shutil
USER="toursmymorocco-ux"
MAIN="https://mymorocco-tours.com"
IMG="https://storage.googleapis.com/mmt_bucket/media/mmtcore/experience_images/"
LOGO=MAIN+"/static/images/logo-header.eb6302df399f.png"
DATE="2026-12-29"
e=lambda s:html.escape(s,quote=True)
ORG={"@type":"TravelAgency","@id":MAIN+"/#organization","name":"My Morocco Tours","url":MAIN+"/","logo":LOGO,"telephone":"+212669841106",
 "address":{"@type":"PostalAddress","streetAddress":"Massira 2 tafilalet 1 Imm. d N° 18","postalCode":"40000","addressLocality":"Marrakech","addressCountry":"MA"}}

def art(slug,tour,img,title,h1,desc,kw,alt,intro,facts,days,why,tips,faq,price,start):
    return dict(slug=slug,tour=MAIN+"/experiences/"+tour+"/",img=IMG+img,title=title,h1=h1,desc=desc,kw=kw,alt=alt,intro=intro,facts=facts,days=days,why=why,tips=tips,faq=faq,price=price,start=start)

SITES=[
dict(repo="morocco-sahara-guide",name="Morocco Sahara Guide",accent="#b4532a",list=MAIN+"/multi-day-tours/",listname="multi-day tours",
 title="Morocco Sahara Guide: Merzouga, Zagora and Desert Routes",h1="Which Sahara route fits the days you have?",
 desc="Compare the main ways to reach the Moroccan Sahara: Zagora in 2 days, Merzouga in 4, or crossing the desert from Fes to Marrakech in 3.",
 kw="Morocco Sahara guide, Merzouga or Zagora, desert tour from Marrakech, Fes to Marrakech desert",
 intro="The dunes are a long way from Marrakech and Fes, so the right desert trip depends mostly on how many nights you can give it. These three guides compare the routes day by day.",
 arts=[
 art("merzouga-4-days-from-marrakech","4-day-private-sahara-tour-from-marrakech-unesco-sites-dades-valley-merzouga-desert","5872596420566049361/a3ee02d9.webp",
  "Marrakech to Merzouga in 4 Days: Route and Costs","Marrakech to Merzouga in 4 days",
  "A day-by-day Marrakech to Merzouga route over 4 days: Ait Ben Haddou, Dades Valley, Todra Gorge, Erg Chebbi, with prices per person.",
  "Marrakech to Merzouga 4 days, Erg Chebbi, Todra Gorge, Dades Valley","Four-day Sahara route from Marrakech to the Merzouga dunes",
  "Merzouga sits beside Erg Chebbi, the large dune field most people picture when they think of the Sahara. Four days is the comfortable length for a round trip from Marrakech: you sleep somewhere different each night and avoid the 9-hour driving days of the 3-day version.",
  [("Length","4 days, 3 nights"),("Start and end","Marrakech"),("Nights","Dades Valley, Merzouga camp, Ouarzazate"),("Price per person","€540 for 2 travellers, €375 for 4")],
  [("Marrakech to the Dades Valley","You cross the High Atlas on the Tizi n'Tichka pass and stop at the ksar of Ait Ben Haddou. The road then follows the palm groves of Skoura and the Valley of Roses to a hotel in the Dades Valley."),
   ("Dades Valley to Merzouga","Todra Gorge is the morning stop, where the cliffs rise to about 300 metres. After lunch in Tinjdad and a look at the fossil workshops in Erfoud, you ride a camel into Erg Chebbi at sunset and sleep in a desert camp."),
   ("Merzouga to Ouarzazate","Sunrise over the dunes, then the market in Rissani. The drive west runs through the Draa Valley to Ouarzazate, known for its film studios."),
   ("Ouarzazate to Marrakech","A shorter day back over the Tizi n'Tichka, with lunch in a Berber village on the way.")],
  "Choose this route if the dunes are the main reason for your trip and you need to finish where you started. If you are ending in Fes or Marrakech after starting in the other, a one-way crossing saves you repeating the road.",
  ["Pack a warm layer: desert nights are cold in winter even after a mild afternoon.","Bring a small overnight bag for the camp and leave the large suitcase in the car.","A scarf protects your face from sand on the camel ride."],
  [("Is 4 days enough for Merzouga from Marrakech?","Yes. It gives you one full evening and sunrise in the dunes, with the driving spread over four days."),("Is it cheaper with more people?","Yes. The vehicle and driver are shared, so the price falls from €540 per person for 2 travellers to €375 for 4.")],320,"Marrakech"),
 art("zagora-2-days-from-marrakech","2-day-private-sahara-tour-marrakech-to-zagora-unesco-sites-camel-trek-luxury-camp","1975276388058174451/04083f7d.webp",
  "Zagora Desert in 2 Days: Is It Worth It?","Zagora in 2 days: is it worth it?",
  "What a 2-day trip from Marrakech to the Zagora desert really involves: driving time, the camp night, prices, and when to choose Merzouga.",
  "Zagora desert 2 days, Zagora or Merzouga, short desert trip Marrakech","Desert camp and camel trek near Zagora",
  "Zagora is the desert you can reach with a single night away from Marrakech. Be clear about the trade: you will drive for about 7 hours each way, and the dunes are smaller than those at Merzouga. For many people with two free days, a night under the stars is still well worth it.",
  [("Length","2 days, 1 night"),("Start and end","Marrakech"),("Driving","About 7 hours each way"),("Price per person","€255 for 2 travellers, €180 for 4")],
  [("Marrakech to Zagora","The route climbs over the High Atlas, stops at Ait Ben Haddou and Ouarzazate, then follows the palm groves of the Draa Valley. A camel takes you to camp for sunset, dinner and Berber music."),
   ("Zagora to Marrakech","You wake early for the sunrise, have breakfast at camp and ride back. Agdez, a small market town, breaks up the return drive.")],
  "Choose Zagora when you have exactly two days. With three or more, go to Merzouga, because the dunes of Erg Chebbi are much larger and the extra time makes the drive feel lighter.",
  ["Start early, since the first day has the most stops.","If winding roads make you ill, take something before the Atlas pass.","Carry cash for lunches, which are not usually included."],
  [("Are there real dunes in Zagora?","Yes, but they are smaller than the ones at Merzouga."),("Can I do Zagora as a day trip?","It is not practical, because the drive is about 7 hours each way.")],140,"Marrakech"),
 art("fes-to-marrakech-desert-3-days","3-day-luxury-desert-adventure-camel-trek-from-fes-to-marrakech","3955865068214429294/56c3c38d.webp",
  "Fes to Marrakech via the Desert in 3 Days","Fes to Marrakech through the desert in 3 days",
  "Travel one way from Fes to Marrakech in 3 days via Ifrane, Merzouga, Todra Gorge and Ait Ben Haddou, with a night in the dunes.",
  "Fes to Marrakech desert, 3 day desert tour Fes, Merzouga from Fes","Camel trek at Erg Chebbi between Fes and Marrakech",
  "If you land in Fes and fly home from Marrakech, the Sahara lies on a sensible line between the two. Going one way means you never drive the same road twice, which is why three days works here when it feels rushed as a round trip from Marrakech.",
  [("Length","3 days, 2 nights"),("Start","Fes"),("End","Marrakech"),("Price per person","€470 for 2 travellers, €305 for 4")],
  [("Fes to Merzouga","You cross the Middle Atlas through Ifrane and the cedar forest near Azrou, where wild macaques live. Lunch is in Midelt, followed by the Ziz Valley oases and a sunset camel ride into Erg Chebbi."),
   ("Merzouga to the Dades Valley","After sunrise, visit Rissani and its souk, then walk between the cliffs of Todra Gorge. The night is in a hotel in the Dades Valley."),
   ("Dades Valley to Marrakech","Ouarzazate and Ait Ben Haddou are the main stops before the road climbs over the Tizi n'Tichka and drops to Marrakech.")],
  "This route suits anyone with an open-jaw flight. It covers the mountains, dunes, gorges and kasbahs in the time a normal transfer and two city nights would take.",
  ["Book flights into Fes and out of Marrakech, or the reverse.","Day one is long, so leave Fes early.","Keep the evening in Marrakech free, as arrival time depends on your stops."],
  [("Does the route work in reverse?","The same places can be linked from Marrakech to Fes, with the dunes on the second night."),("Where do you sleep?","One night in a desert camp at Merzouga and one in a hotel in the Dades Valley.")],240,"Fes"),
 ]),
dict(repo="morocco-imperial-cities-guide",name="Morocco Imperial Cities Guide",accent="#24548c",list=MAIN+"/multi-day-tours/",listname="multi-day tours",
 title="Morocco Imperial Cities Guide: Fes, Rabat, Meknes, Chefchaouen",h1="Fes, Meknes, Rabat and the Blue City",
 desc="Plan a route through Morocco's imperial cities and Chefchaouen, starting from Casablanca, Tangier or Marrakech, with day-by-day stops.",
 kw="Morocco imperial cities, Fes itinerary, Chefchaouen route, Rabat Meknes Volubilis",
 intro="Fes, Meknes, Rabat and Marrakech have each been a capital of Morocco. Where you land decides the best order to see them, so these guides start from three different cities.",
 arts=[
 art("casablanca-7-day-route","morocco-7-day-private-tour-chefchaouen-fes-heritage-merzouga-desert-safari-from-casablanca","3595430081111097451/2ff20728.webp",
  "Morocco in 7 Days from Casablanca: A Full Route","Morocco in 7 days from Casablanca",
  "How to spend one week in Morocco from Casablanca: Rabat, Chefchaouen, Volubilis, Fes, the Merzouga dunes and the Dades Valley.",
  "7 days in Morocco, Casablanca itinerary, Chefchaouen Fes Merzouga","Seven-day Morocco route from Casablanca through Chefchaouen and Fes",
  "One week from Casablanca is enough to see the north, spend a proper day in Fes and still sleep in the Sahara. It is a full week: you change hotel most nights, and the only day without a long drive is the one in Fes.",
  [("Length","7 days, 6 nights"),("Start","Casablanca"),("Main stops","Rabat, Chefchaouen, Fes, Merzouga, Dades"),("Price per person","€1,375 for 2 travellers, €1,005 for 4")],
  [("Casablanca, Rabat, Chefchaouen","See the Hassan II Mosque, then the Hassan Tower and the Kasbah of the Udayas in Rabat before driving into the Rif Mountains."),
   ("Chefchaouen, Volubilis, Meknes, Fes","A slow morning in the blue lanes, then the Roman ruins of Volubilis and the Bab Mansour gate in Meknes."),
   ("Fes on foot","A guided day in the medina: Bab Boujloud, the Bou Inania Madrasa, the Chouara tanneries and Al Quaraouiyine, founded in 859."),
   ("On to the Sahara and the south","The remaining days run through Ifrane and Midelt to the Merzouga dunes, then Rissani, Todra Gorge, the Dades Valley and Ouarzazate.")],
  "Pick this if it is your first visit and you want cities and desert in the same week. If you dislike moving hotels, drop the desert and give Fes and Chefchaouen two nights each.",
  ["Wear flat shoes in Fes, where the medina lanes are steep and uneven.","Non-Muslim visitors can see the Hassan II Mosque on guided visits, so check the times before you go.","In Chefchaouen, go out early for photos without crowds."],
  [("Is 7 days enough for Morocco?","It is enough for one good loop, though not for the whole country. This one leaves out the Atlantic coast south of Casablanca."),("How many days should I spend in Fes?","One full day with a guide covers the main medina sights. Two is more relaxed.")],875,"Casablanca"),
 art("tangier-4-day-loop","4-day-private-cultural-tour-from-tangier-imperial-cities-atlantic-coast-chefchaouen","7557467283160469028/2d0e0ad9.webp",
  "Northern Morocco in 4 Days from Tangier","Northern Morocco in 4 days from Tangier",
  "A 4-day loop from Tangier through Asilah, Rabat, Meknes, Volubilis, Fes and Chefchaouen. Works well straight off the ferry from Spain.",
  "Tangier itinerary, northern Morocco 4 days, Asilah Rabat Fes Chefchaouen","Northern Morocco loop from Tangier to Rabat, Fes and Chefchaouen",
  "Tangier is the natural starting point if you arrive by ferry from Spain. In four days you can go down the Atlantic coast, turn inland to Fes and come back through the Rif Mountains without repeating a road.",
  [("Length","4 days, 3 nights"),("Start and end","Tangier"),("Main stops","Asilah, Rabat, Volubilis, Fes, Chefchaouen"),("Price per person","€744 for 2 travellers, €477 for 4")],
  [("Tangier, Asilah, Rabat","Walk the ramparts and murals of Asilah, then see the Hassan Tower and the Oudayas Kasbah in the capital."),
   ("Rabat, Meknes, Volubilis, Fes","Meknes has the Bab Mansour gate and the mausoleum of Moulay Ismail. Volubilis is close by, with mosaics still in place among the ruins."),
   ("Fes with a guide","The medina is a UNESCO World Heritage site and easy to get lost in. A guide links the tanneries, madrasas and souks in a logical order."),
   ("Fes, Chefchaouen, Tangier","Stop at the Ras El Ma spring and walk up to the Spanish Mosque for the view before returning to Tangier.")],
  "This loop suits short breaks and travellers combining Morocco with southern Spain. It has no desert, since the Sahara is too far from Tangier for four days.",
  ["Allow time for border checks if you are coming off a ferry.","Volubilis has little shade, so take water and a hat.","Site entrance fees are usually extra."],
  [("Can I visit Chefchaouen from Tangier in a day?","Yes, but on this loop it falls naturally on the drive back from Fes."),("Do I need a guide in Fes?","It is not compulsory, but it saves a lot of time in the medina.")],379,"Tangier"),
 art("marrakech-to-fes-and-chefchaouen","from-marrakech-4-day-private-tour-to-imperial-cities-via-chefchaouen","5087964998162701615/1ac09871.webp",
  "Marrakech to Fes and Chefchaouen in 4 Days","Marrakech to Fes and Chefchaouen in 4 days",
  "See Fes, Chefchaouen, Rabat and Casablanca on a 4-day round trip from Marrakech, including the drive across the Middle Atlas.",
  "Marrakech to Chefchaouen, Marrakech to Fes, imperial cities from Marrakech","Imperial cities route from Marrakech via Chefchaouen",
  "Chefchaouen looks close on a map, but it is a long way from Marrakech. Joining it to Fes over four days makes the distance worthwhile, and the return by the coast adds Rabat and Casablanca.",
  [("Length","4 days, 3 nights"),("Start and end","Marrakech"),("Nights","2 in Fes, 1 in Chefchaouen"),("Price per person","€610 for 2 travellers, €410 for 4")],
  [("Marrakech to Fes","The inland road passes Beni Mellal, the springs of the Oum Er-Rbia river and the alpine-style town of Ifrane."),
   ("A day in Fes el Bali","Spend it on foot with a guide: Al Quaraouiyine, the Bou Inania Madrasa, the souks and the Chouara tanneries."),
   ("Fes to Chefchaouen","Drive north into the Rif and spend the afternoon in the blue streets, finishing at the Spanish Mosque."),
   ("Chefchaouen to Marrakech","A long final day with stops at the Hassan Tower in Rabat and the Hassan II Mosque in Casablanca.")],
  "Choose it if you are based in Marrakech and prefer cities to sand. If you can finish elsewhere, flying home from Tangier, Fes or Casablanca removes the longest drive.",
  ["The last day has the most driving, so avoid booking a flight that evening.","Ifrane is noticeably colder than Marrakech in winter.","Buy crafts in Chefchaouen if you like wool and weaving, and leather in Fes."],
  [("How far is Chefchaouen from Marrakech?","Too far for a day trip. Plan at least three nights away."),("Is the desert included?","No. This route stays in the cities, the Middle Atlas and the Rif.")],340,"Marrakech"),
 ]),
dict(repo="marrakech-day-trips-guide",name="Marrakech Day Trips Guide",accent="#3d7050",list=MAIN+"/experiences/",listname="day trips and experiences",
 title="Marrakech Day Trips Guide: Mountains, Coast and Waterfalls",h1="One free day in Marrakech? Start here",
 desc="Compare the best day trips from Marrakech by driving time: Imlil, Ouzoud Waterfalls, Essaouira and Ait Ben Haddou, with prices and tips.",
 kw="Marrakech day trips, Ouzoud waterfalls, Essaouira day trip, Imlil, Ait Ben Haddou",
 intro="The best day out depends on how long you are happy to sit in a car. Imlil is about 1.5 hours away, Ouzoud and Essaouira about 3, and Ait Ben Haddou about 4.",
 arts=[
 art("ouzoud-waterfalls","ouzoud-waterfalls-private-day-trip-from-marrakech-scenic-hike-boat-ride","3422245061636935302/a607322c.webp",
  "Ouzoud Waterfalls from Marrakech: Day Trip Guide","Ouzoud Waterfalls from Marrakech",
  "Plan a day at the 110-metre Ouzoud Waterfalls: driving time from Marrakech, the walk to the pools, the monkeys, the boat ride and costs.",
  "Ouzoud waterfalls, Ouzoud from Marrakech, waterfalls Morocco","Ouzoud Waterfalls on a day trip from Marrakech",
  "At about 110 metres, Ouzoud is among the tallest waterfalls in Morocco. It is roughly three hours from Marrakech by road, which makes it a full but manageable day.",
  [("Length","Full day"),("Drive","About 3 hours each way"),("Height of the falls","About 110 m"),("Price per person","€90 for 2 travellers, €45 for 4")],
  [("Morning","Leave Marrakech around 8:00 and break the drive at a café."),
   ("Midday","Walk from the top of the falls down to the pools through olive trees. Barbary macaques live here and are easy to spot."),
   ("Afternoon","Take the optional boat to the foot of the falls, paid on site, then have lunch at a terrace facing the water. You are back in Marrakech at about 19:30.")],
  "Ouzoud is the pick for families and anyone who wants greenery and an easy walk. If three hours each way sounds like too much, Imlil is half the distance.",
  ["Do not feed the macaques, and keep food in your bag.","Wear shoes with grip, because the lower paths get wet.","Bring cash for lunch and the boat."],
  [("Is the walk difficult?","No, but there are many steps on the way back up."),("Is the boat ride included?","Usually not. It is short, optional and paid at the falls.")],25,"Marrakech"),
 art("essaouira-day-trip","essaouira-private-day-trip-from-marrakech-atlantic-coast-scenic-views-coastal-charm","5265878788760644462/0b98ea5e.webp",
  "Essaouira Day Trip from Marrakech: What to See","Essaouira in a day from Marrakech",
  "What to do with one day in Essaouira from Marrakech: the ramparts, the harbour, the medina, lunch by the port and what to pack for the wind.",
  "Essaouira day trip, Marrakech to Essaouira, Skala de la Ville","Essaouira medina on a day trip from Marrakech",
  "Essaouira is where Marrakech goes to cool down. The walled town sits on the Atlantic about three hours west, and its medina is small enough to see on foot in an afternoon.",
  [("Length","Full day"),("Drive","About 3 hours each way"),("Known for","Ramparts, fishing harbour, wind"),("Price per person","€90 for 2 travellers, €45 for 4")],
  [("Morning","Leave at 8:00. Most drivers stop at a women's argan oil cooperative, where you can see how the nuts are cracked and pressed."),
   ("Midday","Walk the Skala de la Ville and its bronze cannons, then the harbour with its blue fishing boats."),
   ("Afternoon","Have fresh fish for lunch, then choose between the beach, the art galleries and the thuya wood workshops. You return to Marrakech at about 19:00.")],
  "Come here for sea air and a slower pace. It is a poor choice for sunbathing, since the wind blows for much of the year. Kitesurfers love it for the same reason.",
  ["Take a light jacket, even in summer.","Agree on the price of fish before it is cooked.","If you have a spare night, stay over: the town is quieter once the day visitors leave."],
  [("Is one day enough for Essaouira?","Yes for the medina, ramparts and harbour. Stay a night if you want the beach too."),("Is the medina a UNESCO site?","Yes, it is on the World Heritage list.")],25,"Marrakech"),
 art("imlil-atlas-mountains","atlas-mountains-imlil-valley-private-day-adventure","9966750245258234234/aff8a40b.webp",
  "Imlil Day Trip: The Atlas Mountains from Marrakech","Imlil and the Atlas Mountains in a day",
  "Imlil is the closest mountain day trip from Marrakech, about 1.5 hours away. See the walk, the villages, the best season and prices.",
  "Imlil day trip, Atlas Mountains from Marrakech, Toubkal village walk","Imlil valley in the High Atlas near Marrakech",
  "Imlil is a Berber village at the foot of Mount Toubkal, about an hour and a half from Marrakech. It gives you the most time outdoors for the least time in the car.",
  [("Length","Full day"),("Drive","About 1.5 hours each way"),("Walking","Easy to moderate"),("Price per person","€95 for 2 travellers, €47 for 4")],
  [("Morning","The road passes the lake at Lalla Takerkoust and crosses the Kik Plateau, with wide views of the peaks."),
   ("Midday","Walk with a local guide through apple orchards, walnut trees and villages above Imlil."),
   ("Afternoon","Have lunch in Imlil and drive back, with a stop for tea.")],
  "Pick Imlil if you like walking or have limited time. You do not need to be a hiker, because the valley paths suit most fitness levels.",
  ["Wear trainers or walking shoes.","Bring a warm layer from November to March.","Ask before photographing people in the villages."],
  [("Can I climb Toubkal in a day from Marrakech?","No. The summit is a separate trek of at least two days with a guide."),("Is there snow?","The high peaks usually have snow in winter, and the village is much colder than Marrakech.")],27,"Marrakech"),
 art("ait-ben-haddou","kasbah-ait-ben-haddou-unesco-private-day-trip","5304875096476272479/f54b14ba.webp",
  "Ait Ben Haddou Day Trip: Is the Drive Worth It?","Ait Ben Haddou in a day: is the drive worth it?",
  "Ait Ben Haddou is about 4 hours from Marrakech. See what the 12-hour day looks like, what to visit, prices and when to stay overnight.",
  "Ait Ben Haddou day trip, Tizi n'Tichka, Marrakech to Ait Ben Haddou","The ksar of Ait Ben Haddou",
  "Ait Ben Haddou is a fortified village of earth buildings, listed by UNESCO and used as a set for Gladiator and Game of Thrones. The visit is wonderful, but the day is long: around 12 hours, with about 4 hours of driving each way.",
  [("Length","Around 12 hours"),("Drive","About 4 hours each way"),("Known for","UNESCO ksar, film sets"),("Price per person","€90 for 2 travellers, €45 for 4")],
  [("Morning","Cross the High Atlas by the Tizi n'Tichka pass, stopping at viewpoints and in the villages of Taddert and Telouet."),
   ("Midday","Explore the ksar on foot and climb through its lanes for the view, then have lunch facing the walls."),
   ("Afternoon","If time allows, add a photo stop at the film studios in Ouarzazate before the drive back.")],
  "Go for the day if you enjoy mountain roads and have no spare night. If you do, the 2-day Zagora trip stops here too and adds a desert camp.",
  ["Sit in the front if winding roads make you ill.","A local guide inside the ksar is optional and worth it for the history.","Snow can occasionally close the pass in winter, so check conditions."],
  [("Which films were shot at Ait Ben Haddou?","Gladiator and Game of Thrones are the best known."),("Can I combine it with the Sahara?","Not in one day. It is a standard stop on trips of two days or more.")],27,"Marrakech"),
 ]),
]

CSS="""*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font:17px/1.65 Montserrat,"Segoe UI",system-ui,sans-serif;color:#22302f;background:#fff}
a{color:var(--a)}img{max-width:100%;display:block}header{background:#4a7c82;position:sticky;top:0;z-index:5}
.bar{max-width:1120px;margin:auto;padding:8px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.bar img{height:48px;width:auto}nav{display:flex;gap:24px}nav a{color:#fff;text-decoration:none;font-weight:600;font-size:15px;padding:10px 0}nav a:hover,nav a:focus-visible{text-decoration:underline}
#menu{display:none;background:none;border:1px solid #fff;color:#fff;font:inherit;border-radius:6px;padding:8px 14px}
main{max-width:1120px;margin:auto;padding:0 20px}h1{font-size:clamp(30px,5vw,50px);line-height:1.12;font-weight:600;margin:0 0 16px;text-wrap:balance}h2{font-size:27px;line-height:1.25;margin:0 0 14px}h3{font-size:19px;margin:0 0 6px}
.lead{font-size:19px;max-width:65ch;margin:0}.home{padding:60px 0 36px}.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:28px;padding-bottom:56px}
.card{border:1px solid #d9e2e1;border-radius:10px;overflow:hidden;display:flex;flex-direction:column}.card img{height:auto;aspect-ratio:4/3;object-fit:cover;width:100%;background:#dfe9e8}.card div{padding:18px}.card h2{font-size:20px}.card h2 a{text-decoration:none}.card h2 a:hover{text-decoration:underline}.card p{margin:0 0 10px;font-size:15.5px}.meta{color:#566664;font-size:14.5px}
.crumb{font-size:14px;padding:18px 0 0;color:#566664}.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:center;padding:28px 0 44px}.hero img{height:auto;border-radius:10px;aspect-ratio:4/3;object-fit:cover;width:100%;background:#dfe9e8}
section{padding:34px 0;border-top:1px solid #d9e2e1}section>p,section>ul{max-width:68ch}dl{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:18px;margin:0}dt{color:#566664;font-size:14.5px}dd{margin:0;font-weight:600}
.day{display:grid;grid-template-columns:110px 1fr;gap:18px;padding:14px 0;max-width:820px}.day b{color:var(--a)}.day p{margin:0}details{border-bottom:1px solid #d9e2e1;padding:14px 0;max-width:820px}summary{font-weight:600;cursor:pointer}
.next{background:#f1f6f5;border:0;border-radius:10px;padding:28px;margin:20px 0 56px}footer{background:#24393b;color:#e4eded;font-size:15px}footer div{max-width:1120px;margin:auto;padding:34px 20px}footer p{margin:0 0 8px}footer a{color:#fff}
@media(max-width:760px){#menu{display:block}nav{display:none;position:absolute;left:0;right:0;top:100%;background:#4a7c82;flex-direction:column;gap:0;padding:8px 20px 16px}nav.open{display:flex}.hero{grid-template-columns:minmax(0,1fr);gap:24px}.day{grid-template-columns:1fr;gap:2px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}"""
JS="""const b=document.getElementById('menu'),n=document.getElementById('nav');
b.addEventListener('click',()=>{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});"""

def page(s,base,url,title,desc,kw,img,body,graph,home,typ):
    p="" if home else "../"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e(kw)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{typ}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{img}"><meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{p}style.css">
<style>:root{{--a:{s['accent']}}}</style>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)}</script>
</head>
<body>
<header><div class="bar"><a href="{p or './'}"><img src="{LOGO}" alt="My Morocco Tours" height="48"></a>
<button id="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav"><a href="{p or './'}">Home</a><a href="{p or './'}#guides">Guides</a><a href="#contact">Contact</a></nav></div></header>
<main>
{body}
</main>
<footer id="contact"><div><p><strong>{e(s['name'])}</strong> is written and published by My Morocco Tours, a travel agency in Marrakech.</p>
<p>Massira 2 tafilalet 1 Imm. d N° 18, 40000 Marrakech, Morocco</p>
<p><a href="tel:+212669841106">+212 669 841 106</a> · <a href="https://wa.me/212669841106">WhatsApp</a></p>
<p>Prices are the agency's published prices in December 2026 and may change.</p></div></footer>
<script src="{p}script.js"></script>
</body>
</html>
"""
out=pathlib.Path("sites"); shutil.rmtree(out,ignore_errors=True)
for s in SITES:
    base=f"https://{USER}.github.io/{s['repo']}/"; d=out/s['repo']; d.mkdir(parents=True)
    (d/"style.css").write_text(CSS); (d/"script.js").write_text(JS); (d/".nojekyll").write_text("")
    cards="".join(f"""<article class="card"><img src="{a['img']}" alt="{e(a['alt'])}" loading="lazy" width="600" height="450"><div><h2><a href="{a['slug']}/">{e(a['h1'])}</a></h2><p>{e(a['desc'])}</p><p class="meta">{e(a['facts'][0][1])}, starting in {a['start']}</p></div></article>\n""" for a in s['arts'])
    body=f"""<div class="home"><h1>{e(s['h1'])}</h1><p class="lead">{e(s['intro'])}</p></div>
<div class="cards" id="guides">{cards}</div>
<section class="next"><h2>Who writes this guide</h2><p>We are <a href="{MAIN}/">My Morocco Tours</a>, a private tour agency in Marrakech. You can read <a href="{MAIN}/about/">about our team</a> or see all our <a href="{s['list']}">{s['listname']}</a>.</p></section>"""
    g=[ORG,{"@type":"WebSite","@id":base+"#website","name":s['name'],"url":base,"inLanguage":"en","publisher":{"@id":ORG["@id"]}},
       {"@type":"CollectionPage","@id":base,"url":base,"name":s['title'],"description":s['desc'],"isPartOf":{"@id":base+"#website"},
        "mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":base+a['slug']+"/","name":a['h1']} for i,a in enumerate(s['arts'])]}}]
    (d/"index.html").write_text(page(s,base,base,s['title'],s['desc'],s['kw'],s['arts'][0]['img'],body,g,True,"website"))
    for a in s['arts']:
        u=base+a['slug']+"/"; multi=len(a['days'])>=2 and "day" in a['facts'][0][1] and "Full" not in a['facts'][0][1]
        lab=[]
        for i,(t,x) in enumerate(a['days']):
            lab.append("Days 4 to 7" if a['slug']=="casablanca-7-day-route" and i==3 else (f"Day {i+1}" if multi else t))
        days="".join(f"""<div class="day" id="stop-{i+1}"><b>{l}</b><div>{('<h3>'+e(t)+'</h3>') if multi else ''}<p>{e(x)}</p></div></div>""" for i,(l,(t,x)) in enumerate(zip(lab,a['days'])))
        facts="".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k,v in a['facts'])
        faq="".join(f"<details><summary>{e(q)}</summary><p>{e(r)}</p></details>" for q,r in a['faq'])
        body=f"""<p class="crumb"><a href="../">{e(s['name'])}</a> / {e(a['h1'])}</p>
<div class="hero"><div><h1>{e(a['h1'])}</h1><p class="lead">{e(a['intro'])}</p></div><img src="{a['img']}" alt="{e(a['alt'])}" width="800" height="600" fetchpriority="high"></div>
<section id="facts"><h2>At a glance</h2><dl>{facts}</dl></section>
<section id="route"><h2>{'The route, day by day' if multi else 'How the day runs'}</h2>{days}</section>
<section id="choose"><h2>Who this trip suits</h2><p>{e(a['why'])}</p></section>
<section id="tips"><h2>Before you go</h2><ul>{''.join('<li>'+e(t)+'</li>' for t in a['tips'])}</ul></section>
<section id="faq"><h2>Questions people ask</h2>{faq}</section>
<section class="next" id="book"><h2>Do this trip with a private driver</h2><p>We run this route as a private trip. See the <a href="{a['tour']}">full itinerary and current price</a>, compare it with our other <a href="{s['list']}">{s['listname']}</a>, or <a href="{MAIN}/contact/">ask us a question</a>.</p></section>"""
        g=[ORG,{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":s['name'],"item":base},{"@type":"ListItem","position":2,"name":a['h1'],"item":u}]},
         {"@type":"ImageObject","@id":u+"#image","contentUrl":a['img'],"caption":a['alt']},
         {"@type":"BlogPosting","@id":u+"#article","mainEntityOfPage":u,"headline":a['title'],"description":a['desc'],"keywords":a['kw'],"image":{"@id":u+"#image"},"inLanguage":"en","datePublished":DATE,"dateModified":DATE,"author":{"@id":ORG["@id"]},"publisher":{"@id":ORG["@id"]},
          "hasPart":[{"@type":"WebPageElement","@id":u+"#"+i,"name":n} for i,n in [("facts","At a glance"),("choose","Who this trip suits"),("tips","Before you go")]]},
         {"@type":"TouristTrip","@id":u+"#route","name":a['h1'],"description":a['desc'],"image":{"@id":u+"#image"},"provider":{"@id":ORG["@id"]},
          "itinerary":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"description":x} for i,(t,x) in enumerate(a['days'])]},
          "offers":{"@type":"Offer","url":a['tour'],"price":a['price'],"priceCurrency":"EUR","description":"Lowest price per person, for a group of up to 7"}},
         {"@type":"FAQPage","@id":u+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in a['faq']]}]
        (d/a['slug']).mkdir(); (d/a['slug']/"index.html").write_text(page(s,base,u,a['title'],a['desc'],a['kw'],a['img'],body,g,False,"article"))
    urls=[base]+[base+a['slug']+"/" for a in s['arts']]
    (d/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>\n" for u in urls)+"</urlset>\n")
V='googledbef33a8b84ba3f9.html'; B='<meta name="msvalidate.01" content="11F4CF657AA4CAE5FFEBA0D905EFBA28">'
for s in SITES: q=out/s['repo']; (q/V).write_text('google-site-verification: '+V); i=q/'index.html'; i.write_text(i.read_text().replace('</title>','</title>'+B,1))
