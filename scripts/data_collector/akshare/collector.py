import akshare as ak
import os
from loguru import logger

class Config:
    def __init__(self):
        self.out_dir = os.path.expanduser("~/.qlib/csv_data/cn_data")
        self.start_date = "20200101"
        self.end_date = "20250829"
        self.adjust = "hfq"

def collect_stock_code():
    stock_sh_a_spot_em_df = ak.stock_sh_a_spot_em()
    stock_sz_a_spot_em_df = ak.stock_sz_a_spot_em()
    code = stock_sh_a_spot_em_df['代码'].tolist() + stock_sz_a_spot_em_df['代码'].tolist()
    logger.info(f"Collected {len(code)} stock codes.")
    return code

def collect_stock_data(stock_code, config: Config):
    logger.info(f"Collecting data for stock code: {stock_code}")
    stock_data = ak.stock_zh_a_hist(
        symbol=stock_code,
        start_date=config.start_date,
        end_date=config.end_date,
        adjust=config.adjust
    )
    if stock_data is None or stock_data.empty:
        logger.warning(f"No data found for stock code: {stock_code}")
        return
    if stock_data.isnull().values.any():
        logger.warning(f"Data for stock code {stock_code} contains null values.")
        return
    out_dir = config.out_dir
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, f"{stock_code}.csv")
    stock_data.to_csv(out_file, index=False)

def main():
    config = Config()
    stock_codes = collect_stock_code()
    for code in stock_codes:
        collect_stock_data(code, config)

if __name__ == "__main__":
    main()