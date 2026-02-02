from eventSetup import create_app
#startup the backend server
app = create_app()

if __name__ == '__main__':
    app.run()