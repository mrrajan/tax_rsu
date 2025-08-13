# RSU Tax Calculator

This project provides a simple Python script (`rsu.py`) to calculate the Fair Market Value (FMV) and tax withheld for Restricted Stock Units (RSUs) based on event data and currency conversion.

## Features
- Calculates FMV per share in USD
- Calculates total FMV in both USD and INR
- Calculates tax withheld in INR
- Uses a fixed USD to INR conversion rate

## Usage
1. Edit the `event` dictionary in `rsu.py` to match your RSU event details:
    - `released`: Number of shares released
    - `withheld`: Number of shares withheld for tax
    - `tax_usd`: Total tax withheld in USD
2. Run the script:

```bash
python3 rsu.py
```

3. The script will print the calculated FMV and tax withheld in both USD and INR.

## Example
Given the following event:
```python
event = {
    "released": 21,
    "withheld": 8,
    "tax_usd": 1465.28
}
```
Output:
```
RSU Event 1: {'FMV per share (USD)': 183.16, 'Total FMV (USD)': 3846.36, 'Total FMV (INR)': 328818, 'Tax Withheld (INR)': 125244}
FMV (INR): 328818
```

## Customization
- Change the `usd_to_inr` variable to update the conversion rate.
- Modify or extend the script to handle multiple events or input from files as needed.

## Requirements
- Python 3.x

## License
This project is provided as-is for personal use.