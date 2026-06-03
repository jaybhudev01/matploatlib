import matplotlib.pyplot as plt
player_name = [
    "Prabhsimran Singh",
    "Shreyas Iyer",
    "Josh Inglis",
    "Shashank Singh"
]

score = [
    45,
    59,
    32,
    28
]

plt.plot(player_name,score)
plt.xlabel(player_name)
plt.ylabel(score)
plt.title("Yesterday details")
plt.show()