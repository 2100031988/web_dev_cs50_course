def announce(f):
    def wrapper():
        print("About to run the function...")
        f()
        print("Done running with the function")
    return wrapper

@announce
def hello():
    print("hello, world!")

hello()