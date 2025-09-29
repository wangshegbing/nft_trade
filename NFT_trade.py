import os
import requests
from dotenv import load_dotenv
import json

# 加载环境变量
load_dotenv()

API_KEY = os.getenv("OPENSEA_API_KEY")
WALLET_ADDRESS = os.getenv("WALLET_ADDRESS", "").lower()
NFT_CONTRACT = os.getenv("NFT_CONTRACT", "").lower()
CHAIN = os.getenv("CHAIN", "ethereum")

HEADERS = {
    "Content-Type": "application/json",
    "X-API-KEY": API_KEY
}

BASE_URL = "https://api.opensea.io"

def test_assets(with_contract=True):
    if with_contract and NFT_CONTRACT:
        url = f"{BASE_URL}/api/v2/assets?chain={CHAIN}&owner={WALLET_ADDRESS}&asset_contract_address={NFT_CONTRACT}&limit=50"
        print("\n=== 测试获取NFT资产 (带合约参数) ===")
    else:
        url = f"{BASE_URL}/api/v2/assets?chain={CHAIN}&owner={WALLET_ADDRESS}&limit=50"
        print("\n=== 测试获取NFT资产 (不带合约参数) ===")

    resp = requests.get(url, headers=HEADERS)
    print("状态码:", resp.status_code)
    try:
        data = resp.json()
        print("返回JSON:", json.dumps(data, indent=2))
    except:
        print("返回原始内容:", resp.text)

def test_floor_price():
    url = f"{BASE_URL}/api/v2/collections?chain={CHAIN}&asset_contract_address={NFT_CONTRACT}&include_stats=true"
    resp = requests.get(url, headers=HEADERS)
    print("\n=== 测试获取Floor价格 ===")
    print("状态码:", resp.status_code)
    try:
        data = resp.json()
        print("返回JSON:", json.dumps(data, indent=2))
    except:
        print("返回原始内容:", resp.text)

if __name__ == "__main__":
    test_assets(with_contract=True)
    test_assets(with_contract=False)
    if NFT_CONTRACT:
        test_floor_price()
