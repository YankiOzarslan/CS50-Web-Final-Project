# Ne Yesem?
#### Video Demo:  <https://www.youtube.com/watch?v=H4FwqUoWDHo>
#### Description:In this video, I present my CS50 final project. I developed this project to solve a problem I encounter in real life almost every day: 'What should I eat today?' My project helps make meal selection easier, saving time and eliminating indecision.
<br/>
<br/>

Ne Yesem  is a swift application that works as a random food choosing app.
<br/>
The functionalities of the application are:

- Yemek :It means food in turkish and the functionality of the button is when you press it button shows you what to eat in a new screen.
-Icecek:It means drink in turkish and the functionality of the button is when you press it button shows you what to drink in a new screen.
-Tatlı:It means dessert in turkish and the functionality of the button is when you press it button shows you what to eat(dessert) in a new screen.
<br/>

## Prerequisites and How to Run the Code

What things you need to install the software and how to install them.<br/>
A *step-by-step* instructions that tell you how to get the project running.
First of all you need xcode for this project.
After you installed the xcode you shoul see create a new app icon.
Press the create app icon and there will be two files contentview and the name you choose App
Now you are goin to copy my contentview.swift file and paste it on to your contentview file after you done this copy the NeYesem?App.swift and paste it too name you choose App file on yourr xcode
Than code should work fine
But ıf your animations does not work  it means you have to install the lottie files in my code lootie files are writen if you just copy it and search it in google and download it the animations will work too.

## HOW I MADE THE CODE
<br/>
The work was actually in contentview file we are not goin to do work in App file so i am going to explain contentview
Structuring the ContentView

struct ContentView: View {
    var body: some View {
        NavigationView {
            ZStack {
                ...
            }
            .navigationBarHidden(true)
        }
    }
}
ContentView: The main view struct of the application.
NavigationView: Allows navigation between views using NavigationLink.
ZStack: Stacks elements on top of each other.
navigationBarHidden(true): Hides the navigation bar on this screen.

Adding Background Color

Color(red: 39/255, green: 25/255, blue: 23/255)
    .edgesIgnoringSafeArea(.all)

This adds a dark background color matching the theme of the Lottie animation.
edgesIgnoringSafeArea(.all): Ensures the color fills the entire screen, including safe areas.

Full-Screen Lottie Animation

LottieView(animationName: "loading")
    .frame(width: UIScreen.main.bounds.width, height: UIScreen.main.bounds.height)
    .edgesIgnoringSafeArea(.all)

LottieView: Displays a Lottie animation called "loading".
UIScreen.main.bounds: Ensures the animation fills the entire screen.
edgesIgnoringSafeArea(.all): Expands the animation to cover the screen, including safe areas.

Adding Navigation Buttons with Custom Styles

HStack {
    NavigationLink(destination: FoodsView()) {
        Text("Yiyecek")
            .font(.system(size: 18, weight: .bold))
            .foregroundColor(.black)
            .padding()
            .frame(width: 100, height: 100)
            .background(Color(red: 1.0, green: 0.4, blue: 0.4))
            .cornerRadius(15)
    }

    NavigationLink(destination: DrinksView()) {
        Text("İçecek")
            .font(.system(size: 18, weight: .bold))
            .foregroundColor(.black)
            .padding()
            .frame(width: 100, height: 100)
            .background(Color(red: 0.4, green: 0.8, blue: 1.0))
            .cornerRadius(15)
    }

    NavigationLink(destination: DessertsView()) {
        Text("Tatlı")
            .font(.system(size: 18, weight: .bold))
            .foregroundColor(.black)
            .padding()
            .frame(width: 100, height: 100)
            .background(Color(red: 0.8, green: 0.6, blue: 0.4))
            .cornerRadius(15)
    }
}

Rounded corners: Achieved with .cornerRadius(15).
Custom button colors:
Soft Red for the Foods button.
Light Blue for the Drinks button.
Light Brown for the Desserts button.


  Defining FoodsView
  struct FoodsView: View {
    @State private var selectedFood: String? = nil

    let foods = ["Mantı 🥟", "Falafel 🧆", "Pizza 🍕", "Burger 🍔", "Çiğköfte 🌯"]

    var body: some View {
        VStack {
            Text(selectedFood ?? "Bugün Ne Yiyeceksin?")
                .font(.largeTitle)
                .padding()

            Button(action: {
                selectedFood = foods.randomElement()
            }) {
                Text("Günlük Yiyecek")
                    .font(.title2)
                    .padding()
                    .background(Color.blue)
                    .foregroundColor(.white)
                    .cornerRadius(10)
            }
        }
    }
}


@State property: Tracks the currently selected food.
foods array: Contains a list of food items.
Button: When clicked, it updates the selectedFood with a random item from the list.


Conclusion

This SwiftUI project integrates Lottie animations for a smooth visual experience and provides multiple views with custom-styled buttons for navigation. Each button leads to a different section (Foods, Drinks, Desserts) and includes a feature to display a random item when clicked.

<br/>
