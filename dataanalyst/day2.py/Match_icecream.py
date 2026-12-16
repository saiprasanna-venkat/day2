ice_cream = input("Enter an ice cream flavor: ").strip().lower()

match ice_cream:
	case "vanilla" | "chocolate" | "strawberry":
		print(ice_cream ,"ice cream is available.")
	case _:
		print(ice_cream ,"ice cream is not available.")