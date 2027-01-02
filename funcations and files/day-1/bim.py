def bmi(weight_kg: float, height_m: float) -> float:
    """Return BMI of the person, rounded to 1 decimal place.

    BMI = weight in KG / (height in metres squared)
    Raises ValueError if weight or height is not positive.
    """
    if weight_kg <=0 or height_m <= 0:
        raise ValueError("weight_kg and height_m must be positive.")
    return round(weight_kg / height_m ** 2, 1)


def main():
    print(bmi(70, 1.75))
    print(bmi(weight_kg=82.5, height_m=1.8))

if __name__ == "__main__":
    main()
