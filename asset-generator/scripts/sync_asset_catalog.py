from ssm_assets.core import sync_asset_catalog


if __name__ == "__main__":
    result = sync_asset_catalog()
    print(f"Synchronized {len(result['technologies'])} technologies and {len(result['categories'])} categories from the technology tree.")
