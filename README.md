# Car Rental Management System

A command-line based car rental management system that allows users to rent and return vehicles, manage customer information, and track rental transactions.

## Features

- List all available cars with their details
- Rent a car with customer information validation
- Return a rented car and calculate rental cost
- Track total revenue from all transactions
- Data persistence using text files

## Prerequisites

- Python 3.6+

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd car-rental-system
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   python project.py
   ```

2. Use the menu to navigate through the options:
   - `1`: List available cars
   - `2`: Rent a car
   - `3`: Return a car
   - `4`: View total revenue
   - `0`: Exit

## Data Files

The application uses the following text files for data storage:
- `vehicles.txt`: Stores vehicle information
- `customers.txt`: Stores customer information
- `rentedVehicles.txt`: Tracks currently rented vehicles
- `transActions.txt`: Records all completed transactions

## File Formats

### vehicles.txt
```
plate,model,dailyrate,feature1,feature2,...
```

### customers.txt
```
birthdate,firstname,lastname,email
```

### rentedVehicles.txt
```
plate,birthdate,rental_start
```

### transActions.txt
```
plate,birthdate,rental_start,rental_end,days,price
```

## Contributing

1. Fork the repository
2. Create a new branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
