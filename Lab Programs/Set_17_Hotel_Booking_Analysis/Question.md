# Set 17: Hotel Booking Analysis — Questions

**Dataset:** `Hotel_Bookings.csv`

1. Using Python, plot a histogram of `Lead_Time_days` with a KDE curve (`seaborn.histplot(kde=True)`) and add a rug plot with `seaborn.rugplot()`. Describe the booking lead-time pattern.
2. Using Python, draw a grouped bar chart of bookings by `Booking_Channel` and `Cancelled` with `seaborn.countplot(hue='Cancelled')`, and label each channel with its cancellation rate.
3. Using Python, compare `ADR_Rs` by `Hotel_Type` with a notched boxplot (`notch=True`) and a violin plot in two side-by-side subplots. State what each plot reveals that the other does not.
4. Import `Hotel_Bookings.csv` into Tableau. Create a calculated field for revenue (`ADR_Rs × Nights`), a bar chart of revenue by `Booking_Channel`, a scatter plot of `Lead_Time_days` against `ADR_Rs` coloured by `Cancelled`, and a `Hotel_Type` filter. Build a dashboard.
