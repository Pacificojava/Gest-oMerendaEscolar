from school_app import MerendaSchoolApp

application = MerendaSchoolApp().create_app()

if __name__ == '__main__':
    application.run(debug=True)
