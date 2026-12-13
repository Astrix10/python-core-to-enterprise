def fallback():
    print("evaluated")
    return "fallback"

print("ready" or fallback())  # fallback is not called
print("" or fallback())       # fallback is called
print(0 and fallback())       # fallback is not called