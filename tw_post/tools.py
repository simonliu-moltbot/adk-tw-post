import json

def search_zip_code(city: str, district: str) -> str:
    """
    Search for the 3-digit Zip Code in Taiwan based on City and District.
    
    Args:
        city: The city name (e.g., "臺北市", "Taipei City").
        district: The district name (e.g., "信義區", "Xinyi District").
        
    Returns:
        The 3-digit zip code as a string, or "Not Found" if unknown.
    """
    # Simplified dataset for major cities
    data = {
        "臺北市": {
            "中正區": "100", "大同區": "103", "中山區": "104", "松山區": "105", 
            "大安區": "106", "萬華區": "108", "信義區": "110", "士林區": "111", 
            "北投區": "112", "內湖區": "114", "南港區": "115", "文山區": "116"
        },
        "新北市": {
            "板橋區": "220", "汐止區": "221", "深坑區": "222", "石碇區": "223",
            "瑞芳區": "224", "平溪區": "226", "雙溪區": "227", "貢寮區": "228",
            "新店區": "231", "坪林區": "232", "烏來區": "233", "永和區": "234",
            "中和區": "235", "土城區": "236", "三峽區": "237", "樹林區": "238",
            "鶯歌區": "239", "三重區": "241", "新莊區": "242", "泰山區": "243",
            "林口區": "244", "蘆洲區": "247", "五股區": "248", "八里區": "249",
            "淡水區": "251", "三芝區": "252", "石門區": "253"
        },
        "臺中市": {
            "中區": "400", "東區": "401", "南區": "402", "西區": "403", "北區": "404",
            "北屯區": "406", "西屯區": "407", "南屯區": "408"
        },
        "高雄市": {
            "新興區": "800", "前金區": "801", "苓雅區": "802", "鹽埕區": "803",
            "鼓山區": "804", "旗津區": "805", "前鎮區": "806", "三民區": "807",
            "楠梓區": "811", "小港區": "812", "左營區": "813"
        }
    }
    
    # Normalize input (basic)
    city = city.replace("Taipei", "臺北").replace("New Taipei", "新北").replace("Taichung", "臺中").replace("Kaohsiung", "高雄")
    if "市" not in city and len(city) == 2:
        city += "市"
        
    city_data = data.get(city, {})
    return city_data.get(district, "Not Found (Try providing Traditional Chinese names)")

def calculate_postage(mail_type: str, weight_g: int) -> str:
    """
    Calculate domestic postage rates for Taiwan.
    
    Args:
        mail_type: One of "letter" (信函), "postcard" (明信片), "registered" (掛號), "parcel" (包裹).
        weight_g: Weight in grams.
        
    Returns:
        Estimated postage cost description in NTD.
    """
    if mail_type in ["postcard", "明信片"]:
        return "NT$ 5"
    
    if mail_type in ["letter", "信函"]:
        if weight_g <= 20: return "NT$ 8"
        elif weight_g <= 50: return "NT$ 16"
        elif weight_g <= 100: return "NT$ 24"
        elif weight_g <= 250: return "NT$ 45"
        elif weight_g <= 500: return "NT$ 80"
        else: return "NT$ 80 + (consult counter for >500g)"
        
    if mail_type in ["registered", "掛號"]:
        # Registered is usually base rate + 20
        base = 8
        if weight_g <= 20: base = 8
        elif weight_g <= 50: base = 16
        elif weight_g <= 100: base = 24
        
        return f"NT$ {base + 20} (Base {base} + Registered 20)"

    if mail_type in ["parcel", "包裹"]:
        # Domestic parcel rates (simplified)
        if weight_g <= 5000: return "NT$ 70 (Approx for <5kg within same city), NT$ 80 (Cross city)"
        elif weight_g <= 10000: return "NT$ 90 (Same city), NT$ 100 (Cross city)"
        elif weight_g <= 15000: return "NT$ 110 (Same city), NT$ 120 (Cross city)"
        else: return "NT$ 135+ (Check size limits)"

    return "Unknown mail type. Supported: letter, postcard, registered, parcel."

def find_post_office_info(city: str, district: str) -> str:
    """
    Find sample post office locations in a district.
    
    Args:
        city: City name.
        district: District name.
    
    Returns:
        String list of sample post offices.
    """
    # Simulation for demo purposes
    return f"Displaying post offices in {city} {district}:\n1. {district} Main Branch (Open 08:30-17:00)\n2. {district} Second Branch (Open 08:30-17:00)\n(Note: This is a demo dataset. Please visit www.post.gov.tw for real-time map.)"

