import streamlit as st
import pandas as pd
import os

# ==========================================
# 0. EASY CONFIGURATION BOX 
# ==========================================
MY_REAL_UPI_ID = "eeshandadwal@oksbi"  
QR_IMAGE_FILE = "qrcode.png"  

# Permanent Database Files
USER_DB_FILE = "partner_users.csv" 
CUSTOMER_DB_FILE = "customer_users.csv" 

if not os.path.exists(USER_DB_FILE):
    pd.DataFrame(columns=["StoreID", "Password"]).to_csv(USER_DB_FILE, index=False)
    
if not os.path.exists(CUSTOMER_DB_FILE):
    pd.DataFrame(columns=["Phone", "Password", "Name", "FullAddress", "Landmark", "Notes"]).to_csv(CUSTOMER_DB_FILE, index=False)

# 🛒 DYNAMIC INVENTORY DATABASE (Used for Search Features)
dummy_inventory = [
    {"name": "Aashirvaad Atta 5kg", "price": 250, "image": "https://images.unsplash.com/photo-1588964895597-cfccd6e2dbf9?w=500"},
    {"name": "Fresh Milk 1L", "price": 60, "image": "https://images.unsplash.com/photo-1621939514649-280e2ee25f60?w=500"},
    {"name": "Maggi Noodles 140g", "price": 30, "image": "https://images.unsplash.com/photo-1606851185361-9d224d35eb7b?w=500"},
    {"name": "Coca Cola 1.5L", "price": 90, "image": "https://images.unsplash.com/photo-1622483767028-3f66f32aef97?w=500"},
    {"name": "Lays Classic Salted", "price": 20, "image": "https://images.unsplash.com/photo-1566478989037-e1d204d12028?w=500"},
    {"name": "Amul Butter 100g", "price": 55, "image": "https://images.unsplash.com/photo-1588195538326-c5b1e9f80a1b?w=500"}
]

# ==========================================
# 1. PAGE CONFIG & CUSTOM CSS 
# ==========================================
st.set_page_config(page_title="ZapCart Delivery", layout="wide")

page_bg_img = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1534723452862-4c874018d66d?q=80&w=2000&auto=format&fit=crop");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}
[data-testid="stAppViewBlockContainer"] {
    background-color: rgba(15, 23, 42, 0.90) !important;
    padding: 2rem;
    border-radius: 15px;
    margin-top: 20px;
    box-shadow: 0px 8px 25px rgba(0,0,0,0.8);
}
[data-testid="stHeader"] {
    background-color: transparent !important;
}
.top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 25px;
    background-color: rgba(15, 23, 42, 0.95);
    border-radius: 10px;
    border-left: 5px solid #4CAF50;
    margin-bottom: 20px;
}
.logo { font-size: 28px; font-weight: bold; color: #4CAF50; }
.contact { font-size: 16px; color: #FFFFFF; text-align: right; }

h1 {
    color: #FFFFFF !important;
    text-shadow: 2px 2px 5px rgba(0,0,0,1.0) !important;
    background-color: rgba(0, 0, 0, 0.4) !important; 
    padding: 10px 20px !important;
    border-radius: 10px !important;
    margin-bottom: 20px !important;
}
h2, h3 {
    color: #FFFFFF !important; 
    background-color: rgba(46, 125, 50, 0.85) !important; 
    padding: 10px 15px !important; 
    border-radius: 8px !important; 
    border-left: 5px solid #4CAF50 !important; 
    margin-top: 20px !important; 
    margin-bottom: 15px !important;
    text-shadow: 1px 1px 3px rgba(0,0,0,0.8) !important;
}
label p {
    color: #FFFFFF !important;
    font-weight: bold !important;
    font-size: 16px !important;
    text-shadow: 2px 2px 4px rgba(0,0,0,1.0) !important;
    background-color: rgba(0, 0, 0, 0.5) !important; 
    padding: 2px 8px !important;
    border-radius: 4px !important;
    display: inline-block !important;
}
.stMarkdown p, .stText {
    color: #F8FAFC !important; 
    font-size: 16px !important;
    text-shadow: 1px 1px 3px rgba(0,0,0,0.8) !important;
}
.stAlert p {
    color: #1E293B !important; 
    text-shadow: none !important;
}
</style>
"""
st.markdown(page_bg_img, unsafe_allow_html=True)

# ==========================================
# 2. TOP NAVIGATION BAR
# ==========================================
st.markdown("""
<div class="top-bar">
    <div class="logo">🛒 ZapCart Delivery</div>
    <div class="contact">
        <strong>Any Help or Queries? Contact Customer Care:</strong><br>
        📞 +91 6280249079 &nbsp; | &nbsp; ✉️ 123eeshandadwal@gmail.com
    </div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 3. STATE MANAGEMENT & LOGIN ROUTING
# ==========================================
if 'late_cancellation_flag' not in st.session_state:
    st.session_state['late_cancellation_flag'] = False 
if 'show_payment_gateway' not in st.session_state:
    st.session_state['show_payment_gateway'] = False

if 'logged_in_partner' not in st.session_state:
    st.session_state['logged_in_partner'] = None
if 'is_master_admin' not in st.session_state:
    st.session_state['is_master_admin'] = False
if 'logged_in_customer_data' not in st.session_state:
    st.session_state['logged_in_customer_data'] = None

portal_selection = st.sidebar.selectbox("Access Portal", ["Customer Portal", "Partner Store", "Driver Login"])

# ==========================================
# 4. CUSTOMER PORTAL
# ==========================================
if portal_selection == "Customer Portal":
    
    if st.session_state['logged_in_customer_data'] is None:
        st.title("Rapid Groceries in Talwara ⚡")
        st.markdown("Log in to order, or sign up to save your delivery address permanently.")
        
        c_tab1, c_tab2 = st.tabs(["Log In", "Sign Up"])
        
        with c_tab1:
            st.subheader("Welcome Back")
            login_phone = st.text_input("Mobile Number (+91)", key="c_login_phone")
            login_pass = st.text_input("Password", type="password", key="c_login_pass")
            if st.button("Log In to ZapCart"):
                customers_df = pd.read_csv(CUSTOMER_DB_FILE)
                customers_df['Phone'] = customers_df['Phone'].astype(str)
                user_row = customers_df[(customers_df['Phone'] == str(login_phone)) & (customers_df['Password'] == login_pass)]
                if not user_row.empty:
                    st.success("Login successful!")
                    st.session_state['logged_in_customer_data'] = user_row.iloc[0].to_dict()
                    st.rerun()
                else:
                    st.error("Incorrect Mobile Number or Password. Please try again.")

        with c_tab2:
            st.subheader("Create Your ZapCart Account")
            col_a, col_b = st.columns(2)
            with col_a:
                new_phone = st.text_input("Mobile Number (This is your Login ID)", placeholder="10 digit number")
                new_name = st.text_input("Full Name")
                new_pass = st.text_input("Create Password", type="password")
            with col_b:
                new_full_address = st.text_area("Complete Address (House No, Village/Street, City, Pincode)", height=68)
                new_landmark = st.text_input("Nearby Landmark (Crucial for Villages)")
            if st.button("Sign Up & Save Address"):
                if len(new_phone) < 10 or not new_name or not new_pass or not new_full_address:
                    st.error("Please fill in your Phone, Name, Password, and Full Address.")
                else:
                    customers_df = pd.read_csv(CUSTOMER_DB_FILE)
                    customers_df['Phone'] = customers_df['Phone'].astype(str)
                    if str(new_phone) in customers_df['Phone'].values:
                        st.error("This mobile number is already registered. Please Log In.")
                    else:
                        new_user = pd.DataFrame({"Phone": [new_phone], "Password": [new_pass], "Name": [new_name], "FullAddress": [new_full_address], "Landmark": [new_landmark], "Notes": [""]})
                        updated_df = pd.concat([customers_df, new_user], ignore_index=True)
                        updated_df.to_csv(CUSTOMER_DB_FILE, index=False)
                        st.success("Account created successfully! You can now Log In.")

    else:
        customer = st.session_state['logged_in_customer_data']
        col1, col2 = st.columns([4, 1])
        with col2:
            if st.button("Log Out"):
                st.session_state['logged_in_customer_data'] = None
                st.session_state['show_payment_gateway'] = False
                st.rerun()

        st.title(f"Welcome back, {customer['Name']}! ⚡")
        st.info(f"**📍 Delivering to your saved address:** {customer['FullAddress']} (Near: {customer['Landmark']})")

        st.divider()
        st.subheader("🛒 Live Search & Inventory")
        
        # 🔍 NEW: CUSTOMER SEARCH BAR
        customer_search = st.text_input("🔍 Search for daily essentials, groceries, snacks...")
        
        # Filter Logic
        filtered_items = [item for item in dummy_inventory if customer_search.lower() in item['name'].lower()]
        
        if not filtered_items:
            st.warning("No products found matching your search.")
        else:
            # Display items dynamically in two columns
            cols = st.columns(2)
            for index, item in enumerate(filtered_items):
                with cols[index % 2]:
                    st.image(item['image'], caption=f"{item['name']} - ₹{item['price']}")
                    st.button("Add to Cart", key=f"cust_btn_{item['name']}")

        st.divider()
        
        if st.button("Proceed to Secure Checkout"):
            st.session_state['show_payment_gateway'] = True

        if st.session_state['show_payment_gateway']:
            st.subheader("💳 Step 4: Scan & Pay")
            tax_rate = 0.10 if st.session_state['late_cancellation_flag'] else 0.05
            st.write(f"**Current Service Tax:** {tax_rate * 100}%")
            st.info("Direct UPI Payment: Verified Admin Gateway. Fully secured.")
            if os.path.exists(QR_IMAGE_FILE):
                st.image(QR_IMAGE_FILE, caption="Official ZapCart Scan & Pay QR", width=300)
            else:
                st.error(f"⚠️ QR Image file '{QR_IMAGE_FILE}' not found in folder.")
            st.code(f"UPI ID: {MY_REAL_UPI_ID}", language="text")
            
            if st.button("✅ I Have Paid - Confirm Order"):
                st.success(f"🎉 Order Placed Successfully, {customer['Name']}!")
                st.session_state['show_payment_gateway'] = False 

# ==========================================
# 5. PARTNER STORE & ADMIN PORTAL
# ==========================================
elif portal_selection == "Partner Store":
    
    if st.session_state['logged_in_partner'] is None:
        st.title("Partner Store Access 🏪")
        tab1, tab2 = st.tabs(["Log In", "Sign Up"])
        with tab1:
            st.subheader("Log In to Your Store")
            login_id = st.text_input("Store ID / Username", key="login_id")
            login_pass = st.text_input("Password", type="password", key="login_pass")
            if st.button("Log In"):
                if login_id == "admin_eeshan" and login_pass == "supersecret2026":
                    st.session_state['logged_in_partner'] = "Master Admin"
                    st.session_state['is_master_admin'] = True
                    st.rerun()
                else:
                    users_df = pd.read_csv(USER_DB_FILE)
                    user_row = users_df[(users_df['StoreID'] == login_id) & (users_df['Password'] == login_pass)]
                    if not user_row.empty:
                        st.success("Login successful!")
                        st.session_state['logged_in_partner'] = login_id
                        st.session_state['is_master_admin'] = False
                        st.rerun()
                    else:
                        st.error("Incorrect Store ID or Password.")

        with tab2:
            st.subheader("Register a New Partner Store")
            new_id = st.text_input("Create a Store ID (Username)", key="new_id")
            new_pass = st.text_input("Create a Password", type="password", key="new_pass")
            confirm_pass = st.text_input("Confirm Password", type="password", key="confirm_pass")
            if st.button("Sign Up Now"):
                if new_pass != confirm_pass:
                    st.error("Passwords do not match!")
                elif len(new_id) < 3:
                    st.error("Store ID must be at least 3 characters.")
                else:
                    users_df = pd.read_csv(USER_DB_FILE)
                    if new_id in users_df['StoreID'].values or new_id == "admin_eeshan":
                        st.error("This Store ID is already taken.")
                    else:
                        new_user = pd.DataFrame({"StoreID": [new_id], "Password": [new_pass]})
                        updated_df = pd.concat([users_df, new_user], ignore_index=True)
                        updated_df.to_csv(USER_DB_FILE, index=False)
                        st.success("Account created successfully!")

    else:
        col1, col2 = st.columns([4, 1])
        with col2:
            if st.button("Log Out"):
                st.session_state['logged_in_partner'] = None
                st.session_state['is_master_admin'] = False
                st.rerun()
        
        # --- ADMIN DASHBOARD ---
        if st.session_state['is_master_admin']:
            st.title("🔒 Master Admin: Profit & Loss Ledger")
            
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Total Gross Payout", "₹0")
            m2.metric("Partner Payouts", "₹0")
            m3.metric("Driver Fees", "₹0")
            m4.metric("Your Net Profit", "₹0")
            
            st.subheader("📊 Live Order Ledger")
            
            # 🔍 NEW: ADMIN SEARCH BAR
            admin_search = st.text_input("🔍 Search Database by Order ID (e.g., #10824)...")
            
            # Dummy ledger for demonstration of search
            ledger_data = pd.DataFrame({
                "Order ID": ["#10824", "#10825", "#10826"],
                "Timestamp": ["09-06-2026 15:30", "09-06-2026 15:45", "09-06-2026 16:10"],
                "Total Cost": ["₹150.00", "₹300.00", "₹90.00"],
                "Tax Collected": ["₹7.50", "₹30.00", "₹4.50"],
                "Net Platform Revenue": ["₹37.50", "₹60.00", "₹18.00"]
            })
            
            # Filter Logic
            if admin_search:
                filtered_ledger = ledger_data[ledger_data['Order ID'].str.contains(admin_search, case=False)]
            else:
                filtered_ledger = ledger_data
                
            st.dataframe(filtered_ledger, use_container_width=True)
            
            csv = ledger_data.to_csv(index=False).encode('utf-8')
            st.download_button(label="Download Database (CSV)", data=csv, file_name='zapcart_ledger.csv', mime='text/csv')

        # --- PARTNER STORE DASHBOARD ---
        else:
            current_store = st.session_state['logged_in_partner']
            st.title(f"Dashboard 🏪 | {current_store}")
            
            st.subheader("📦 Live Orders (Items to Bag)")
            st.info("No active orders to fulfill at the moment.")
            
            st.divider()
            st.subheader("📋 Search Your Inventory")
            
            # 🔍 NEW: PARTNER SEARCH BAR
            partner_search = st.text_input("🔍 Check stock by item name...")
            
            # Filter Logic
            filtered_partner_items = [item for item in dummy_inventory if partner_search.lower() in item['name'].lower()]
            
            if not filtered_partner_items:
                st.warning("Item not found in your inventory.")
            else:
                for item in filtered_partner_items:
                    st.write(f"✅ **{item['name']}** - Listed Price: ₹{item['price']}")
            
            st.divider()
            st.subheader("Manage Live Inventory")
            st.file_uploader("Upload New Grocery Product Image")

# ==========================================
# 6. DRIVER PORTAL
# ==========================================
elif portal_selection == "Driver Login":
    st.title("ZapCart Delivery Fleet 🛵")
    st.error("No public sign-ups allowed.")
    driver_id = st.text_input("Enter Secure Driver ID", type="password")
    if driver_id == "driver123":
        st.success("Authentication Success.")
        st.subheader("Active Deliveries")
        st.info("No active delivery routes at the moment. Waiting for dispatch.")