import SwiftUI
import Lottie

struct ContentView: View {
    var body: some View {
        NavigationView {
            ZStack {
                // Background color to match Lottie file's background color
                Color(red: 39/255, green: 25/255, blue: 23/255)
                    .edgesIgnoringSafeArea(.all)

                // Full-screen Lottie Animation Background
                LottieView(animationName: "loading")
                    .frame(width: UIScreen.main.bounds.width, height: UIScreen.main.bounds.height)
                    .edgesIgnoringSafeArea(.all)

                VStack {
                    Spacer()

                    // Buttons slightly higher, rounded corners, and specific colors
                    HStack {
                        NavigationLink(destination: FoodsView()) {
                            Text("Yiyecek")
                                .font(.system(size: 18, weight: .bold)) // Kalın ve büyük yazı tipi
                                                                .foregroundColor(.black)
                                .padding()
                                .frame(width: 100, height: 100)
                                .background(Color(red: 1.0, green: 0.4, blue: 0.4)) // Soft Red
                                .cornerRadius(15)
                        }

                        NavigationLink(destination: DrinksView()) {
                            Text("İçecek")
                                .font(.system(size: 18, weight: .bold)) // Kalın ve büyük yazı tipi
                                                                .foregroundColor(.black)
                                .padding()
                                .frame(width: 100, height: 100)
                                .background(Color(red: 0.7, green: 0.9, blue: 1.0)) // Light Blue
                                .cornerRadius(15)
                        }

                        NavigationLink(destination: DessertsView()) {
                            Text("Tatlı")
                                .font(.system(size: 18, weight: .bold)) // Kalın ve büyük yazı tipi
                                                                .foregroundColor(.black)
                                .padding()
                                .frame(width: 100, height: 100)
                                .background(Color(red: 0.8, green: 0.7, blue: 0.5)) // Light Brown
                                .cornerRadius(15)
                        }
                    }
                    .padding(.bottom, 30) // Move buttons slightly higher
                }
            }
            .navigationBarHidden(true) // Hide the navigation bar on the initial screen
        }
    }
}

struct FoodsView: View {
    @State private var selectedFood: String? = nil

    let foods = [


            "Mantı 🥟",
            "Falafel 🧆",
            "Mac and Cheese 🧀🍝",
            "Çiğ Köfte 🌶️",
            "Dürüm 🌯",
            "Çıtır Tavuk Tenders 🍗",
            "Burger 🍔",
            "Cantık 🥟",
            "Pide 🍕",
            "Gözleme 🫓",
            "Çorba 🍲",
            "Tavuk Kanat 🍗",
            "Döner 🥙",
            "Sandviç 🥪",
            "Kokoreç 🌮",
            "Sucuk Ekmek 🥖🌭",
            "Ekmek Arası Köfte 🥪",
            "Kumpir 🥔",
            "Spaghetti 🍝",
            "Adana Kebap 🥩",
            "Beyti Kebap 🥩",
            "Urfa Kebap 🥩",
            "Patlıcanlı Kebap 🍆🥩",
            "Patates Kızartması/Soğan Halkası/Mozzarella Stick 🍟🧅🧀",
            "Hot Dog 🌭",
            "İnegöl Köfte 🥩",
            "İçli Köfte 🧆",
            "Tantuni 🥙",
            "Tandır 🍖",
            "İskender 🥩",
            "Börek 🥟",
            "Lahmacun 🥙",
            "Pizza 🍕",
            "Erişte 🍜",
            "Ramen 🍜",
            "Noodle 🍜",
            "Sushi 🍣",
            "Taco 🌮",
            "Biftek 🥩",
            "Tost 🥪",
            "Simit 🥯",
            "Poğaça 🥐",
            "Edirne Ciğeri 🥩",
            "Ciğer Kavurma 🥩",
            "Yaprak Ciğer 🥩",
            "Arnavut Ciğeri 🥩",
            "Midye Dolma 🦪",
            "Nohut Pilav 🍚",
            "Enchilada 🌯",
            "Burrito 🌯",
            "Fajita 🌮",
            "Quesadilla 🌮🧀",
            "Lazanya 🍝",
            "Risotto 🍚",
            "Kalamar Tava 🦑",
            "Hamsi Tava 🐟",
            "Balık Tava 🐟",
            "Norveç Somon 🐟",
            "Kavurma 🍖",
            "Güveç 🍲",
            "Kuru Fasulye Pilav 🍛",
            "Yaprak Sarması 🍃",
            "Patlıcan Musakka 🍆🍲",
            "Orman Kebabı 🍖",
            "Külbastı 🥩",
            "İzmir Köfte 🥩",
            "Pita 🫓",
            "Wrap 🌯",
            "Tikka Masala 🍛",
            "İtalyan Köftesi 🥩🍝",
            "Penne 🍝",
            "Tortellini 🍝",
            "Fettuccine 🍝",
            "Schnitzel 🍖",
            "Rosto Köfte 🥩",
            "Kadınbudu Köfte 🥩",
            "Elbasan Tava 🍲",
            "Mücver 🥒",
            "Tas Kebabı 🍖",
            "Yahni 🍲",
            "Et Sote 🥩",
            "Robespierre 🍖",
            "Tofu 🍲"
        ]


    var body: some View {
        ZStack {
            Color(red: 39/255, green: 25/255, blue: 23/255)
                .edgesIgnoringSafeArea(.all)

            VStack {
                // Lottie Animation
                LottieView(animationName: "foods")
                    .frame(width: 300, height: 300)

                Spacer() // Pushes the button to the bottom

                // Button to select a random food
                Button(action: {
                    selectedFood = foods.randomElement()
                }) {
                    Text("Ne Yesem ?")
                        .font(.system(size: 18, weight: .bold)) // Kalın ve büyük yazı tipi
                                                        .foregroundColor(.black)
                        .padding()
                        .frame(width: 150, height: 150)
                        .background(Color(red: 0.8, green: 0.5, blue: 0.5))
                        .cornerRadius(15)
                }

                if let selectedFood = selectedFood {
                    Text(selectedFood)
                        .font(.largeTitle)
                        .foregroundColor(.white)
                        .padding()
                        .multilineTextAlignment(.center)
                }

                Spacer() // Pushes the content to the bottom
                    .frame(height: 50) // Adds space before the bottom edge of the screen
            }
        }
    }
}

struct DrinksView: View {
    @State private var selectedDrink: String? = nil

    let drinks = ["Iced Tea 🍵",
        "Espresso ☕",
        "Caffè Americano ☕",
        "Caffè Latte ☕🥛",
        "Cappuccino ☕🥛",
        "Caramel Macchiato ☕🍮",
        "Flat White ☕🥛",
        "Caffè Mocha ☕🍫",
        "White Chocolate Mocha ☕🍫",
        "Caramel Frappuccino 🧋🍮",
        "Mocha Frappuccino 🧋🍫",
        "Java Chip Frappuccino 🧋🍫",
        "Espresso Frappuccino 🧋",
        "Vanilla Bean Frappuccino 🧋",
        "Iced Americano 🧊☕",
        "Iced Latte 🧋",
        "Iced Caramel Macchiato 🧋🍮",
        "Iced White Chocolate Mocha 🧋🍫",
        "Cold Brew 🧊☕",
        "Nitro Cold Brew 🧊☕",
        "Iced Shaken Espresso 🧋",
        "Pumpkin Spice Latte (sezonluk) ☕🎃",
        "Peppermint Mocha (sezonluk) ☕🍬",
        "Toasted White Chocolate Mocha (sezonluk) ☕🍫",
        "Chestnut Praline Latte (sezonluk) ☕🌰",
        "Türk Kahvesi ☕",
        "Siyah Çay 🫖",
        "Yeşil Çay 🍵",
        "Beyaz Çay 🍃",
        "Oolong Çayı 🍂",
        "Pu-erh Çayı 🍂",
        "Rooibos Çayı 🍵",
        "Herbal Çay (Bitki Çayı) 🍵",
        "Chai Çayı ☕",
        "Matcha Çayı 🍵",
        "İngiliz Tarzı Çay 🫖",
        "Türk Çayı 🍵",
        "Buzlu Çay 🧊🍵",
        "Earl Grey Çayı 🫖",
        "Yasemin Çayı 🌸🍵",
        "Darjeeling Çayı 🍂",
        "Assam Çayı 🍂",
        "Papatya Çayı 🌼🍵",
        "Salep 🌰",
        "Vanilya Milkshake 🍦🥛",
        "Çikolata Milkshake 🍫🥛",
        "Çilek Milkshake 🍓🥛",
        "Muz Milkshake 🍌🥛",
        "Karamel Milkshake 🍮🥛",
        "Limonata 🍋",
        "Enerji İçeceği ⚡",
        "Çikolatalı Süt 🥛🍫",
        "Soğuk Kahve 🧋",
        "Ayran 🥛",
        "Gazoz 🥤",
        "Soda 🥤",
        "Meyve Suyu 🥤",
        "Meyve Smoothie 🥤",
        "Yeşil Smoothie 🥤",
        "Su 💧",
        "Çikolata Frappe 🍫🧋",
        "Vanilya Frappe 🍦🧋",
        "Çilek Frappe 🍓🧋",
        "Mocha Frappe ☕🍫🧋",
        "Karamel Frappe 🍮🧋",
        "Oreo Frappe 🍪🧋",
        "Muz Frappe 🍌🧋",
        "Kahve Frappe ☕🧋",
        "Beyaz Çikolata Frappe 🍫🧋",
        "Fındık Frappe 🌰🧋"
    ]


    var body: some View {
        ZStack {
            Color(red: 39/255, green: 25/255, blue: 23/255)
                .edgesIgnoringSafeArea(.all)

            VStack {
                // Lottie Animation
                LottieView(animationName: "drink")
                    .frame(width: 300, height: 300)

                Spacer() // Pushes the button to the bottom

                // Button to select a random drink
                Button(action: {
                    selectedDrink = drinks.randomElement()
                }) {
                    Text("Ne İçsem ?")
                        .font(.system(size: 18, weight: .bold)) // Kalın ve büyük yazı tipi
                                                        .foregroundColor(.black)
                        .padding()
                        .frame(width: 150, height: 150)
                        .background(Color(red: 0.8, green: 0.5, blue: 0.5))
                        .cornerRadius(15)
                }

                if let selectedDrink = selectedDrink {
                    Text(selectedDrink)
                        .font(.largeTitle)
                        .foregroundColor(.white)
                        .padding()
                        .multilineTextAlignment(.center)
                }

                Spacer() // Pushes the content to the bottom
                    .frame(height: 50) // Adds space before the bottom edge of the screen
            }
        }
    }
}

struct DessertsView: View {
    @State private var selectedDessert: String? = nil

    let desserts = [ "Baklava 🍯", "Kadayıf 🍯", "Künefe 🍯", "Sütlaç 🥛", "Revani 🍰",
                     "Güllaç 🍶", "Şekerpare 🍪", "Tulumba 🍩", "Lokma 🍩", "Cheesecake 🍰🧀",
                     "Tiramisu 🍰", "Brownie 🍫🍰", "Profiterol 🍰", "Sufle 🍫🍰", "Kek 🍰",
                     "Pasta 🍰", "Elmalı Kek 🍎🍰", "Çilekli Pasta 🍓🍰", "Havuçlu Kek 🥕🍰",
                     "Meyve Tartı 🍑🍰", "Karamel Puding 🍮", "Muzlu Pasta 🍌🍰", "Kremalı Kek 🍰",
                     "Çikolatalı Kek 🍫🍰", "Çikolatalı Mousse 🍫🥛", "Çikolatalı Truffle 🍫🍬",
                     "Karamelli Tatlı 🍮", "Meyve Tatlısı 🍎🍑🍍", "Fırın Sütlaç 🥛",
                     "Çilekli Çörek 🍓🍩", "Çikolatalı Çörek 🍩🍫", "Cevizli Kek 🌰🍰",
                     "Bademli Kek 🌰🍰", "Hindistancevizli Kek 🥥🍰", "Şeftalili Tatlı 🍑🍯",
                     "Mandalinalı Kek 🍊🍰", "Limonlu Kek 🍋🍰", "Gelin Çöreği 🍩🍰",
                     "Karamel Çörek 🍮🍩", "Armutlu Tatlı 🍐🍯", "Çilekli Kremalı Kek 🍓🍰",
                     "Yaseminli Kek 🌸🍰", "Vanilyalı Kek 🍦🍰", "Kuru Kayısı Tatlısı 🍑🍯",
                     "Karamel Çikolata 🍮🍫", "Sütlü Çörek 🍩🥛", "Gelin Böreği 🥐🍰",
                     "Kremalı Profiterol 🍰🧀", "Yoğurtlu Kek 🥛🍰", "Meyve Puding 🍓🥛",
                     "Fındıklı Kek 🌰🍰", "Peynirli Tatlı 🧀🍰", "Fındıklı Çikolata 🌰🍫",
                     "Çilekli Truffle 🍓🍫", "Çikolatalı Ekmek Tatlısı 🍫🍞", "Elmalı Tarçınlı Kek 🍎🍰",
                     "Fındıklı Puding 🌰🥛", "Meyve Karışımı 🍇🍎🍍", "Tatlı Börek 🍰",
                     "Tuzlu Kek Tatlısı 🍰", "Bademli Puding 🌰🥛", "Yaban Mersinli Kek 🫐🍰",
                     "Kestane Şekeri 🌰🍬", "İncir Tatlısı 🍑🍯", "Çikolatalı Sufle 🍫🍰",
                     "Çilekli Milkshake 🍓🥤", "Kremalı Çilek Tatlısı 🍓🥛", "Çikolatalı Puding 🍫🥛",
                     "Muzlu Puding 🍌🥛", "Fıstıklı Çikolata 🥜🍫", "Vanilya Milkshake 🍦🥛",
                     "Çikolata Milkshake 🍫🥛", "Çilek Milkshake 🍓🥛", "Muz Milkshake 🍌🥛",
                     "Karamel Milkshake 🍮🥛", "Çilekli Karamel 🍓🍮", "Hindistancevizli Puding 🥥🥛",
                     "Meyve Smoothie 🍓🥤", "Papatya Tatlısı 🌼🍯", "Peynir Tatlısı 🧀🍰",
                     "Çilekli Tiramisu 🍓🍰", "Fındıklı Çikolata 🌰🍫", "Meyve Karışımı 🍇🍎🍍",
                     "Tuzlu Çörek 🍩", "Gelin Böreği 🥐🍰", "Çilekli Puding 🍓🥛",
                     "Limonlu Kek 🍋🍰", "Vanilyalı Tatlı 🍦🍰", "Pastel de Nata 🍮",
                     "Küçük Pasta veya Tart 🥧", "Churros 🍩", "Panna Cotta 🍮",
                     "Gelato 🍦", "Cannoli 🍰"]

    var body: some View {
        ZStack {
            Color(red: 39/255, green: 25/255, blue: 23/255)
                .edgesIgnoringSafeArea(.all)

            VStack {
                // Lottie Animation
                LottieView(animationName: "cookie")
                    .frame(width: 300, height: 300)

                Spacer() // Pushes the button to the bottom

                // Button to select a random dessert
                Button(action: {
                    selectedDessert = desserts.randomElement()
                }) {
                    Text("Ne Yesem ?")
                        .font(.system(size: 18, weight: .bold)) // Kalın ve büyük yazı tipi
                                                        .foregroundColor(.black)
                        .padding()
                        .frame(width: 150, height: 150)
                        .background(Color(red: 0.8, green: 0.5, blue: 0.5))
                        .cornerRadius(15)
                }

                if let selectedDessert = selectedDessert {
                    Text(selectedDessert)
                        .font(.largeTitle)
                        .foregroundColor(.white)
                        .padding()
                        .multilineTextAlignment(.center)
                }

                Spacer() // Pushes the content to the bottom
                    .frame(height: 50) // Adds space before the bottom edge of the screen
            }
        }
    }
}

struct LottieView: UIViewRepresentable {
    var animationName: String

    func makeUIView(context: Context) -> UIView {
        let view = UIView()
        let animationView = LottieAnimationView(name: animationName)
        animationView.contentMode = .scaleAspectFit
        animationView.loopMode = .loop
        animationView.play()
        animationView.translatesAutoresizingMaskIntoConstraints = false

        view.addSubview(animationView)

        NSLayoutConstraint.activate([
            animationView.widthAnchor.constraint(equalTo: view.widthAnchor),
            animationView.heightAnchor.constraint(equalTo: view.heightAnchor)
        ])

        return view
    }

    func updateUIView(_ uiView: UIView, context: Context) {
        // Update UIView if needed
    }
}
