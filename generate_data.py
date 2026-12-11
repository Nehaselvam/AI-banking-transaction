"""
Banking Transaction & Fraud Analytics System - Synthetic Data Generator
Generates realistic relational data for 5,000+ customers, 7,000+ accounts,
8,000+ cards, 500+ merchants, and 100,000+ transactions with embedded fraud patterns.
"""

import os
import random
import datetime
import numpy as np
import pandas as pd

# Set random seeds for reproducibility
np.random.seed(42)
random.seed(42)

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
os.makedirs(DATA_DIR, exist_ok=True)

# Configuration Constants
NUM_CUSTOMERS = 5500
NUM_ACCOUNTS = 7500
NUM_CARDS = 8500
NUM_MERCHANTS = 600
NUM_TRANSACTIONS = 105000

# Geographic reference data (State -> [Cities])
LOCATIONS = {
    "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Thane", "Nashik"],
    "Delhi": ["New Delhi", "North Delhi", "South Delhi", "Dwarka"],
    "Karnataka": ["Bengaluru", "Mysuru", "Mangaluru", "Hubballi"],
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Salem"],
    "Telangana": ["Hyderabad", "Warangal", "Nizamabad"],
    "West Bengal": ["Kolkata", "Howrah", "Durgapur", "Siliguri"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot"],
    "Rajasthan": ["Jaipur", "Jodhpur", "Udaipur", "Kota"],
    "Uttar Pradesh": ["Lucknow", "Noida", "Kanpur", "Varanasi", "Agra"],
    "Kerala": ["Kochi", "Thiruvananthapuram", "Kozhikode", "Thrissur"]
}

STATES = list(LOCATIONS.keys())

FIRST_NAMES_MALE = [
    "Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Reyansh", "Muhammad", "Sai", "Arnav", "Ayaan",
    "Krishna", "Ishaan", "Shaurya", "Atharva", "Advik", "Pranav", "Advaith", "Aaryan", "Dhruv", "Kabir",
    "Ritvik", "Ananya", "Rohan", "Rahul", "Amit", "Vikram", "Suresh", "Ramesh", "Deepak", "Sanjay",
    "Manoj", "Rajesh", "Prakash", "Manish", "Alok", "Kunal", "Gaurav", "Nitin", "Sachin", "Sunil"
]

FIRST_NAMES_FEMALE = [
    "Saanvi", "Aanya", "Aadhya", "Aaradhya", "Ananya", "Pari", "Anika", "Navya", "Diya", "Avani",
    "Myra", "Sara", "Ira", "Riya", "Kavya", "Anvi", "Sneha", "Pooja", "Priya", "Neha",
    "Divya", "Swati", "Anjali", "Shreya", "Meera", "Deepa", "Sunita", "Anita", "Geeta", "Rekha",
    "Shikha", "Tanvi", "Nandini", "Komal", "Preeti", "Payal", "Richa", "Simran", "Vandana", "Rashmi"
]

LAST_NAMES = [
    "Sharma", "Verma", "Patel", "Mehta", "Shah", "Reddy", "Rao", "Nair", "Pillai", "Iyer",
    "Iyengar", "Mukherjee", "Banerjee", "Chatterjee", "Bose", "Ghosh", "Singh", "Kaur", "Gupta", "Agarwal",
    "Jain", "Bansal", "Mittal", "Chopra", "Malhotra", "Kapoor", "Khanna", "Bhatia", "Deshmukh", "Kulkarni",
    "Patil", "Joshi", "Shinde", "Gaikwad", "Chavan", "Pawar", "Menon", "Pillai", "Das", "Dutta"
]

OCCUPATIONS = [
    ("Software Engineer", 750000, 2400000),
    ("Data Analyst", 550000, 1600000),
    ("Business Analyst", 600000, 1800000),
    ("Doctor", 900000, 3500000),
    ("Teacher / Professor", 350000, 950000),
    ("Accountant / CA", 500000, 2000000),
    ("Bank Manager", 700000, 2200000),
    ("Sales Executive", 300000, 850000),
    ("Marketing Manager", 650000, 1900000),
    ("Civil Engineer", 450000, 1300000),
    ("Lawyer", 600000, 2800000),
    ("Retail Business Owner", 400000, 3000000),
    ("Govt Employee", 450000, 1200000),
    ("Consultant", 800000, 2800000),
    ("Graphic Designer", 350000, 900000),
    ("Student", 0, 120000),
    ("Retired", 300000, 900000)
]

MERCHANT_NAMES_BY_CAT = {
    "GROCERY": ["BigBasket Online", "Blinkit Fast", "Zepto Express", "DMart Supercenter", "Reliance Fresh", "Nature's Basket", "More Retail", "Spencers Mart"],
    "DINING": ["Zomato Food", "Swiggy Bites", "Dominos Pizza", "McDonalds India", "Starbucks Coffee", "Barbeque Nation", "Haldirams Sweets", "Cafe Coffee Day"],
    "ELECTRONICS": ["Croma Megastore", "Reliance Digital", "Vijay Sales", "Apple Store India", "Samsung Plaza", "Lenovo Exclusive", "Poorvika Mobiles"],
    "ONLINE_RETAIL": ["Amazon India", "Flipkart Online", "Myntra Fashion", "Ajio Trends", "Nykaa Beauty", "Tata CLiQ", "Meesho Mart"],
    "TRAVEL": ["MakeMyTrip Ltd", "IRCTC Rail", "IndiGo Airlines", "Air India", "Uber India Mobility", "Ola Cabs", "Yatra Online", "RedBus Tickets"],
    "ENTERTAINMENT": ["BookMyShow", "PVR INOX Cinemas", "Netflix India", "Hotstar Premium", "Spotify India", "SonyLIV Subscriptions"],
    "HEALTHCARE": ["Apollo Pharmacy", "MedPlus Mart", "1mg Healthcare", "Fortis Hospital", "Max Healthcare", "Dr Lal PathLabs"],
    "UTILITIES": ["Tata Power", "BSES Yamuna", "Airtel Postpaid", "Jio Infocomm", "Adani Gas", "MGL Gas"],
    "LUXURY": ["Tanishq Jewellers", "Kalyan Jewellers", "Titan Watch Studio", "Montblanc Boutique", "Ethos Luxury Watches", "Louis Vuitton Mumbai"],
    "GAMBLING": ["Dream11 Gaming", "MPL Games", "Betway India", "Stake Global Gaming", "PokerBaazi Hub", "Junglee Rummy"],
    "CRYPTO": ["CoinDCX Exchange", "WazirX Crypto", "Binance Global", "CoinSwitch Kuber", "ZebPay Exchange"]
}

MERCHANT_RISK_MAP = {
    "GROCERY": ("LOW", 0.95),
    "DINING": ("LOW", 0.95),
    "UTILITIES": ("LOW", 0.98),
    "HEALTHCARE": ("LOW", 0.95),
    "ONLINE_RETAIL": ("MEDIUM", 0.85),
    "TRAVEL": ("MEDIUM", 0.80),
    "ENTERTAINMENT": ("MEDIUM", 0.88),
    "ELECTRONICS": ("MEDIUM", 0.80),
    "LUXURY": ("HIGH", 0.60),
    "GAMBLING": ("CRITICAL", 0.20),
    "CRYPTO": ("CRITICAL", 0.20)
}

BRANCHES = [
    "Nariman Point Branch, Mumbai", "Connaught Place Branch, Delhi", "MG Road Branch, Bengaluru",
    "Anna Salai Branch, Chennai", "Banjara Hills Branch, Hyderabad", "Park Street Branch, Kolkata",
    "SG Highway Branch, Ahmedabad", "Civil Lines Branch, Jaipur", "Hazratganj Branch, Lucknow",
    "Kochi Marine Drive Branch", "Pune Camp Branch, Pune", "Indiranagar Branch, Bengaluru"
]


def generate_customers():
    print(f"Generating {NUM_CUSTOMERS} customers...")
    customers = []
    
    start_date = datetime.date(2018, 1, 1)
    end_date = datetime.date(2025, 1, 1)
    
    for i in range(1, NUM_CUSTOMERS + 1):
        cust_id = f"CUST{i:06d}"
        gender = random.choice(["M", "F"])
        first_name = random.choice(FIRST_NAMES_MALE) if gender == "M" else random.choice(FIRST_NAMES_FEMALE)
        last_name = random.choice(LAST_NAMES)
        
        # Age between 19 and 72
        birth_year = random.randint(1954, 2006)
        birth_month = random.randint(1, 12)
        birth_day = random.randint(1, 28)
        dob = datetime.date(birth_year, birth_month, birth_day)
        
        state = random.choice(STATES)
        city = random.choice(LOCATIONS[state])
        country = "India"
        
        occ_name, min_inc, max_inc = random.choice(OCCUPATIONS)
        income = round(random.uniform(min_inc, max_inc) / 10000) * 10000 if max_inc > 0 else 0
        
        days_between = (end_date - start_date).days
        cust_since = start_date + datetime.timedelta(days=random.randint(0, days_between))
        
        customers.append({
            "customer_id": cust_id,
            "first_name": first_name,
            "last_name": last_name,
            "gender": gender,
            "date_of_birth": dob.isoformat(),
            "city": city,
            "state": state,
            "country": country,
            "occupation": occ_name,
            "income": income,
            "customer_since": cust_since.isoformat()
        })
        
    df = pd.DataFrame(customers)
    df.to_csv(os.path.join(DATA_DIR, "customers.csv"), index=False)
    print(f"Saved {len(df)} customers to data/customers.csv")
    return df


def generate_accounts(customers_df):
    print(f"Generating {NUM_ACCOUNTS} accounts...")
    accounts = []
    cust_ids = customers_df["customer_id"].tolist()
    cust_since_map = dict(zip(customers_df["customer_id"], customers_df["customer_since"]))
    
    acc_id_counter = 1
    
    # Ensure every customer has at least 1 account
    for cid in cust_ids:
        acc_id = f"ACC{acc_id_counter:07d}"
        acc_id_counter += 1
        
        acc_type = random.choices(["SAVINGS", "CURRENT", "SALARY", "FIXED_DEPOSIT"], weights=[0.60, 0.15, 0.20, 0.05])[0]
        branch = random.choice(BRANCHES)
        
        open_date_start = datetime.date.fromisoformat(cust_since_map[cid])
        days_after = random.randint(0, 365)
        open_date = min(open_date_start + datetime.timedelta(days=days_after), datetime.date(2025, 6, 1))
        
        status = random.choices(["ACTIVE", "DORMANT", "CLOSED", "SUSPENDED"], weights=[0.92, 0.04, 0.03, 0.01])[0]
        
        if acc_type == "SAVINGS":
            balance = round(random.expovariate(1/45000) + 1500, 2)
            limit = 0.0
        elif acc_type == "SALARY":
            balance = round(random.expovariate(1/65000) + 5000, 2)
            limit = 50000.0 if random.random() < 0.3 else 0.0
        elif acc_type == "CURRENT":
            balance = round(random.expovariate(1/180000) + 25000, 2)
            limit = float(random.choice([100000, 250000, 500000, 1000000]))
        else: # FIXED_DEPOSIT
            balance = round(random.choice([50000, 100000, 250000, 500000, 1000000, 2500000]), 2)
            limit = 0.0
            
        accounts.append({
            "account_id": acc_id,
            "customer_id": cid,
            "account_type": acc_type,
            "branch": branch,
            "account_open_date": open_date.isoformat(),
            "account_status": status,
            "current_balance": balance,
            "credit_limit": limit
        })
        
    # Generate remaining secondary accounts for random customers
    remaining = NUM_ACCOUNTS - len(accounts)
    for _ in range(remaining):
        acc_id = f"ACC{acc_id_counter:07d}"
        acc_id_counter += 1
        cid = random.choice(cust_ids)
        acc_type = random.choices(["CURRENT", "SAVINGS", "FIXED_DEPOSIT"], weights=[0.4, 0.4, 0.2])[0]
        branch = random.choice(BRANCHES)
        open_date = datetime.date(2020, 1, 1) + datetime.timedelta(days=random.randint(0, 1800))
        status = random.choices(["ACTIVE", "DORMANT", "CLOSED"], weights=[0.90, 0.06, 0.04])[0]
        balance = round(random.uniform(5000, 350000), 2)
        limit = 150000.0 if acc_type == "CURRENT" else 0.0
        
        accounts.append({
            "account_id": acc_id,
            "customer_id": cid,
            "account_type": acc_type,
            "branch": branch,
            "account_open_date": open_date.isoformat(),
            "account_status": status,
            "current_balance": balance,
            "credit_limit": limit
        })
        
    df = pd.DataFrame(accounts)
    df.to_csv(os.path.join(DATA_DIR, "accounts.csv"), index=False)
    print(f"Saved {len(df)} accounts to data/accounts.csv")
    return df


def generate_cards(accounts_df):
    print(f"Generating {NUM_CARDS} cards...")
    cards = []
    card_id_counter = 1
    
    active_accs = accounts_df[accounts_df["account_status"] != "CLOSED"].to_dict("records")
    
    for acc in active_accs:
        # Give primary debit card
        card_id = f"CARD{card_id_counter:07d}"
        card_id_counter += 1
        
        issue_date = datetime.date.fromisoformat(acc["account_open_date"]) + datetime.timedelta(days=random.randint(1, 14))
        expiry_date = issue_date + datetime.timedelta(days=365 * 5)
        
        network = random.choices(["RUPAY", "VISA", "MASTERCARD", "AMEX"], weights=[0.40, 0.35, 0.22, 0.03])[0]
        status = "ACTIVE" if expiry_date > datetime.date.today() and acc["account_status"] == "ACTIVE" else "EXPIRED"
        
        cards.append({
            "card_id": card_id,
            "customer_id": acc["customer_id"],
            "account_id": acc["account_id"],
            "card_type": "DEBIT",
            "card_network": network,
            "issue_date": issue_date.isoformat(),
            "expiry_date": expiry_date.isoformat(),
            "card_status": status
        })
        
    # Generate credit cards
    remaining = NUM_CARDS - len(cards)
    for _ in range(remaining):
        acc = random.choice(active_accs)
        card_id = f"CARD{card_id_counter:07d}"
        card_id_counter += 1
        
        issue_date = datetime.date.fromisoformat(acc["account_open_date"]) + datetime.timedelta(days=random.randint(30, 700))
        expiry_date = issue_date + datetime.timedelta(days=365 * 4)
        network = random.choices(["VISA", "MASTERCARD", "RUPAY", "AMEX"], weights=[0.45, 0.35, 0.12, 0.08])[0]
        status = random.choices(["ACTIVE", "BLOCKED", "EXPIRED"], weights=[0.92, 0.04, 0.04])[0]
        
        cards.append({
            "card_id": card_id,
            "customer_id": acc["customer_id"],
            "account_id": acc["account_id"],
            "card_type": "CREDIT",
            "card_network": network,
            "issue_date": issue_date.isoformat(),
            "expiry_date": expiry_date.isoformat(),
            "card_status": status
        })
        
    df = pd.DataFrame(cards)
    df.to_csv(os.path.join(DATA_DIR, "cards.csv"), index=False)
    print(f"Saved {len(df)} cards to data/cards.csv")
    return df


def generate_merchants():
    print(f"Generating {NUM_MERCHANTS} merchants...")
    merchants = []
    
    categories = list(MERCHANT_NAMES_BY_CAT.keys())
    
    for i in range(1, NUM_MERCHANTS + 1):
        mid = f"MERCH{i:05d}"
        category = random.choices(
            categories,
            weights=[0.18, 0.18, 0.10, 0.16, 0.10, 0.08, 0.07, 0.05, 0.04, 0.02, 0.02]
        )[0]
        
        base_names = MERCHANT_NAMES_BY_CAT[category]
        base_name = random.choice(base_names)
        suffix = f" #{random.randint(101, 999)}" if random.random() < 0.65 else ""
        merchant_name = f"{base_name}{suffix}"
        
        state = random.choice(STATES)
        city = random.choice(LOCATIONS[state])
        
        # Risk level according to category profile
        default_risk, prob_default = MERCHANT_RISK_MAP[category]
        if random.random() < prob_default:
            risk_level = default_risk
        else:
            risk_level = random.choice(["LOW", "MEDIUM", "HIGH", "CRITICAL"])
            
        merchants.append({
            "merchant_id": mid,
            "merchant_name": merchant_name,
            "merchant_category": category,
            "city": city,
            "state": state,
            "country": "India",
            "risk_level": risk_level
        })
        
    df = pd.DataFrame(merchants)
    df.to_csv(os.path.join(DATA_DIR, "merchants.csv"), index=False)
    print(f"Saved {len(df)} merchants to data/merchants.csv")
    return df


def generate_transactions_and_fraud(customers_df, accounts_df, cards_df, merchants_df):
    print(f"Generating {NUM_TRANSACTIONS} transactions with realistic distributions & fraud patterns...")
    
    # Pre-build lookup mappings for fast generation
    cust_dict = customers_df.set_index("customer_id").to_dict("index")
    acc_list = accounts_df[accounts_df["account_status"] != "CLOSED"].to_dict("records")
    
    # Account to Cards mapping
    acc_cards_map = {}
    for _, card in cards_df[cards_df["card_status"] == "ACTIVE"].iterrows():
        acc_id = card["account_id"]
        if acc_id not in acc_cards_map:
            acc_cards_map[acc_id] = []
        acc_cards_map[acc_id].append(card["card_id"])
        
    merchants_list = merchants_df.to_dict("records")
    high_risk_merchants = [m for m in merchants_list if m["risk_level"] in ["HIGH", "CRITICAL"]]
    
    # Temporal range: past 18 months (Jan 2024 to mid 2025)
    start_dt = datetime.datetime(2024, 1, 1, 0, 0, 0)
    end_dt = datetime.datetime(2025, 6, 30, 23, 59, 59)
    total_seconds = int((end_dt - start_dt).total_seconds())
    
    transactions = []
    
    # We will generate base transactions (approx 98,000) and specific injected fraud clusters (approx 7,000)
    tx_id_counter = 1
    
    PAYMENT_METHODS = ["CARD", "UPI", "NET_BANKING", "ATM", "BANK_TRANSFER"]
    PAYMENT_WEIGHTS = [0.35, 0.42, 0.10, 0.08, 0.05]
    
    TX_TYPES = ["PAYMENT", "DEBIT", "TRANSFER", "WITHDRAWAL", "CREDIT"]
    TX_WEIGHTS = [0.55, 0.22, 0.12, 0.08, 0.03]
    
    DEVICES = ["MOBILE_APP", "WEB_BROWSER", "POS_TERMINAL", "ATM_KIOSK", "UNKNOWN"]
    
    # Generate 98,000 regular transactions
    NUM_REGULAR = NUM_TRANSACTIONS - 7000
    
    for _ in range(NUM_REGULAR):
        tx_id = f"TXN{tx_id_counter:08d}"
        tx_id_counter += 1
        
        acc = random.choice(acc_list)
        acc_id = acc["account_id"]
        cid = acc["customer_id"]
        cust = cust_dict[cid]
        
        # Timestamp
        tx_seconds = random.randint(0, total_seconds)
        tx_time = start_dt + datetime.timedelta(seconds=tx_seconds)
        
        # Payment method & Type
        pm = random.choices(PAYMENT_METHODS, weights=PAYMENT_WEIGHTS)[0]
        
        if pm == "CARD":
            tx_type = random.choices(["PAYMENT", "DEBIT"], weights=[0.85, 0.15])[0]
            avail_cards = acc_cards_map.get(acc_id, [])
            card_id = random.choice(avail_cards) if avail_cards else None
            merchant = random.choice(merchants_list)
            merchant_id = merchant["merchant_id"]
            device = random.choice(["POS_TERMINAL", "WEB_BROWSER", "MOBILE_APP"])
            loc = cust["city"] if random.random() < 0.88 else merchant["city"]
        elif pm == "UPI":
            tx_type = random.choices(["PAYMENT", "TRANSFER", "DEBIT"], weights=[0.65, 0.25, 0.10])[0]
            card_id = None
            merchant = random.choice(merchants_list) if tx_type == "PAYMENT" else None
            merchant_id = merchant["merchant_id"] if merchant else None
            device = "MOBILE_APP"
            loc = cust["city"] if random.random() < 0.92 else random.choice(LOCATIONS[cust["state"]])
        elif pm == "ATM":
            tx_type = "WITHDRAWAL"
            avail_cards = acc_cards_map.get(acc_id, [])
            card_id = random.choice(avail_cards) if avail_cards else None
            merchant_id = None
            device = "ATM_KIOSK"
            loc = cust["city"]
        elif pm == "NET_BANKING":
            tx_type = random.choices(["PAYMENT", "TRANSFER", "CREDIT"], weights=[0.50, 0.40, 0.10])[0]
            card_id = None
            merchant = random.choice(merchants_list) if tx_type == "PAYMENT" else None
            merchant_id = merchant["merchant_id"] if merchant else None
            device = "WEB_BROWSER"
            loc = cust["city"]
        else: # BANK_TRANSFER
            tx_type = random.choices(["TRANSFER", "CREDIT"], weights=[0.70, 0.30])[0]
            card_id = None
            merchant_id = None
            device = random.choice(["WEB_BROWSER", "MOBILE_APP"])
            loc = cust["city"]
            
        # Amount: Log-normal distribution typical of retail banking
        if tx_type == "CREDIT":
            amount = round(random.uniform(5000, 150000), 2)
        elif tx_type == "WITHDRAWAL":
            amount = round(random.choice([500, 1000, 2000, 5000, 10000, 15000, 20000]), 2)
        else:
            # Typical retail transaction: median ~₹1,200, 95% < ₹25,000
            raw_amt = np.random.lognormal(mean=7.2, sigma=1.1)
            amount = round(max(20.0, min(raw_amt, 85000.0)), 2)
            
        status = random.choices(["SUCCESS", "FAILED", "PENDING"], weights=[0.93, 0.05, 0.02])[0]
        
        transactions.append({
            "transaction_id": tx_id,
            "account_id": acc_id,
            "card_id": card_id,
            "merchant_id": merchant_id,
            "transaction_date": tx_time.strftime("%Y-%m-%d %H:%M:%S"),
            "transaction_type": tx_type,
            "transaction_amount": amount,
            "payment_method": pm,
            "transaction_status": status,
            "location": loc,
            "device_type": device
        })

    print(f"Generated {len(transactions)} base transactions. Now injecting realistic fraud clusters...")
    
    # INJECT REALISTIC FRAUD CLUSTERS:
    # 1. Unusual Amount Spikes (e.g. ₹95,000 - ₹350,000 on accounts with avg spending ₹2,000)
    for _ in range(1500):
        tx_id = f"TXN{tx_id_counter:08d}"
        tx_id_counter += 1
        acc = random.choice(acc_list)
        cust = cust_dict[acc["customer_id"]]
        tx_time = start_dt + datetime.timedelta(seconds=random.randint(0, total_seconds))
        merch = random.choice(high_risk_merchants) if random.random() < 0.6 else random.choice(merchants_list)
        pm = random.choice(["CARD", "NET_BANKING", "UPI"])
        card_id = random.choice(acc_cards_map.get(acc["account_id"], [None])) if pm == "CARD" else None
        
        transactions.append({
            "transaction_id": tx_id,
            "account_id": acc["account_id"],
            "card_id": card_id,
            "merchant_id": merch["merchant_id"],
            "transaction_date": tx_time.strftime("%Y-%m-%d %H:%M:%S"),
            "transaction_type": "PAYMENT",
            "transaction_amount": round(random.uniform(90000, 320000), 2),
            "payment_method": pm,
            "transaction_status": random.choices(["SUCCESS", "FAILED"], weights=[0.75, 0.25])[0],
            "location": random.choice(["Siliguri", "Kota", "Varanasi", "Dubai", "London", cust["city"]]),
            "device_type": random.choice(["UNKNOWN", "WEB_BROWSER", "MOBILE_APP"])
        })
        
    # 2. Rapid Consecutive Transactions (Burst within 60-180 seconds on same account)
    for _ in range(500):
        acc = random.choice(acc_list)
        base_time = start_dt + datetime.timedelta(seconds=random.randint(0, total_seconds))
        burst_size = random.randint(3, 6)
        merch = random.choice(merchants_list)
        pm = random.choice(["CARD", "UPI"])
        card_id = random.choice(acc_cards_map.get(acc["account_id"], [None])) if pm == "CARD" else None
        
        for step in range(burst_size):
            tx_id = f"TXN{tx_id_counter:08d}"
            tx_id_counter += 1
            curr_time = base_time + datetime.timedelta(seconds=step * random.randint(20, 60))
            
            transactions.append({
                "transaction_id": tx_id,
                "account_id": acc["account_id"],
                "card_id": card_id,
                "merchant_id": merch["merchant_id"],
                "transaction_date": curr_time.strftime("%Y-%m-%d %H:%M:%S"),
                "transaction_type": "PAYMENT",
                "transaction_amount": round(random.uniform(15000, 48000), 2),
                "payment_method": pm,
                "transaction_status": "SUCCESS" if step < burst_size - 1 else "FAILED",
                "location": merch["city"],
                "device_type": "MOBILE_APP"
            })
            
    # 3. Multiple Failed Transactions followed by High Value Attempt
    for _ in range(400):
        acc = random.choice(acc_list)
        base_time = start_dt + datetime.timedelta(seconds=random.randint(0, total_seconds))
        card_id = random.choice(acc_cards_map.get(acc["account_id"], [None]))
        merch = random.choice(high_risk_merchants)
        
        # 3 failed attempts
        for fail_i in range(3):
            tx_id = f"TXN{tx_id_counter:08d}"
            tx_id_counter += 1
            f_time = base_time + datetime.timedelta(seconds=fail_i * 90)
            transactions.append({
                "transaction_id": tx_id,
                "account_id": acc["account_id"],
                "card_id": card_id,
                "merchant_id": merch["merchant_id"],
                "transaction_date": f_time.strftime("%Y-%m-%d %H:%M:%S"),
                "transaction_type": "PAYMENT",
                "transaction_amount": round(random.uniform(50000, 95000), 2),
                "payment_method": "CARD",
                "transaction_status": "FAILED",
                "location": "Moscow" if random.random() < 0.4 else "Unknown Location",
                "device_type": "UNKNOWN"
            })
            
        # 1 subsequent attempt
        tx_id = f"TXN{tx_id_counter:08d}"
        tx_id_counter += 1
        s_time = base_time + datetime.timedelta(seconds=350)
        transactions.append({
            "transaction_id": tx_id,
            "account_id": acc["account_id"],
            "card_id": card_id,
            "merchant_id": merch["merchant_id"],
            "transaction_date": s_time.strftime("%Y-%m-%d %H:%M:%S"),
            "transaction_type": "PAYMENT",
            "transaction_amount": round(random.uniform(75000, 180000), 2),
            "payment_method": "CARD",
            "transaction_status": "SUCCESS",
            "location": "Unknown Location",
            "device_type": "UNKNOWN"
        })
        
    # 4. Location Anomaly / High Risk Merchant Clusters
    for _ in range(1200):
        tx_id = f"TXN{tx_id_counter:08d}"
        tx_id_counter += 1
        acc = random.choice(acc_list)
        merch = random.choice(high_risk_merchants)
        tx_time = start_dt + datetime.timedelta(seconds=random.randint(0, total_seconds))
        
        transactions.append({
            "transaction_id": tx_id,
            "account_id": acc["account_id"],
            "card_id": random.choice(acc_cards_map.get(acc["account_id"], [None])),
            "merchant_id": merch["merchant_id"],
            "transaction_date": tx_time.strftime("%Y-%m-%d %H:%M:%S"),
            "transaction_type": "PAYMENT",
            "transaction_amount": round(random.uniform(35000, 120000), 2),
            "payment_method": "NET_BANKING",
            "transaction_status": random.choices(["SUCCESS", "FAILED"], weights=[0.8, 0.2])[0],
            "location": random.choice(["Kyiv", "Lagos", "Tbilisi", "Unknown Location", "Phnom Penh"]),
            "device_type": "UNKNOWN"
        })

    tx_df = pd.DataFrame(transactions)
    # Sort chronologically
    tx_df["transaction_date"] = pd.to_datetime(tx_df["transaction_date"])
    tx_df = tx_df.sort_values("transaction_date").reset_index(drop=True)
    # Re-assign sequential IDs after sort
    tx_df["transaction_id"] = [f"TXN{i+1:08d}" for i in range(len(tx_df))]
    tx_df["transaction_date"] = tx_df["transaction_date"].dt.strftime("%Y-%m-%d %H:%M:%S")
    
    tx_df.to_csv(os.path.join(DATA_DIR, "transactions.csv"), index=False)
    print(f"Saved {len(tx_df)} transactions to data/transactions.csv")
    return tx_df


def main():
    print("=" * 60)
    print("STARTING BANKING SYNTHETIC DATA GENERATION ENGINE")
    print("=" * 60)
    
    cust_df = generate_customers()
    acc_df = generate_accounts(cust_df)
    card_df = generate_cards(acc_df)
    merch_df = generate_merchants()
    tx_df = generate_transactions_and_fraud(cust_df, acc_df, card_df, merch_df)
    
    print("=" * 60)
    print("SYNTHETIC DATASET GENERATION COMPLETE:")
    print(f"  • Customers   : {len(cust_df):,}")
    print(f"  • Accounts    : {len(acc_df):,}")
    print(f"  • Cards       : {len(card_df):,}")
    print(f"  • Merchants   : {len(merch_df):,}")
    print(f"  • Transactions: {len(tx_df):,}")
    print("=" * 60)


if __name__ == "__main__":
    main()
