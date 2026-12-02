import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="06f20dd4-3797-4a93-8781-d87208e78e73",
    name="Add iPhone to Cart and Verify",
    tc_id="TC-1",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"product_name": "iPhone", "cart_contains_product_name": "true", "product_name_cart_quantity": "1"},
    auto_heal_version="AH2",
    default_action_timeout_ms=60000,
    default_navigation_timeout_ms=60000,
    kane_run_v4=True,
)

@testmu.test
async def test(page: Page):
    async with testmu.step('Navigate to https://ecommerce-playground.lambdatest.io/', instruction_id='cf67c4e3-2f33-4c62-a659-4496ec1ae0e3'):
        await page.goto("https://ecommerce-playground.lambdatest.io/")
    
    async with testmu.step('Typing iPhone in the search box', instruction_id='804c8a1e-2451-4a7b-8f05-0f24600b5bf0'):
        element_0 = page.locator("internal:role=textbox[name=\"Search For Products\"i]")
        
        await testmu.fill(element_0, "iPhone")
    
    async with testmu.step('Scroll into view: PRIMARY: Search for \'iPhone\'; role=button; text="\uf002 Search" | HINTS: container=header, next to the search field', instruction_id='31c52db8-3bb1-4ef9-8097-73a1e105050d'):
        element_1 = page.locator("internal:role=button[name=\" Search\"i]")
        await element_1.evaluate("el => el.scrollIntoView({block: 'center'})")
    
    async with testmu.step('Clicking Search for iPhone', instruction_id='6f9b4226-01c0-48e2-9bf4-37fd7594ba09'):
        _loc_1 = page.locator("internal:role=button[name=\" Search\"i]")
        
        await _loc_1.click()
    _condition_met = False
    _until_retries = 0
    while _until_retries < 10:
        print(f"[until-loop] iteration {_until_retries + 1}/10")
        async with testmu.step('Waiting for the search results page to finish loading', instruction_id='b68d1f19-646e-43bb-af37-36a867ca569a'):
            await page.wait_for_timeout(500)
        await page.wait_for_timeout(500)
        if await testmu.check_until_condition(page, 'the heading "Search - iPhone" is visible'):
            _condition_met = True
            break
        _until_retries += 1
    set_var("__result__", {"condition_met": _condition_met, "retries": _until_retries + 1})
    
    async with testmu.step('Reading the product name from the first search result'):
        set_var('product_name', await testmu.textual_analyzer(page, wrapped_js="(els) => {\n  const __m = {102: 0};\n  const el = (i) => els[__m[i]];\n  const __v = (el(102).innerText.trim());\n  return (typeof __v === 'boolean' ? String(__v) : __v);\n}", locators=['internal:role=link[name="iPhone"i] >> nth=1'], query='the product name from the first search result', expected_value='', needs_unit_conversion=False, operator='equals', transforms=['strip'], condition='The product name from the first search result is saved as {{product_name}}.'))
    
    async with testmu.step('Scrolling down to the first search result purchase controls', instruction_id='2fdc4e8c-faac-4770-9354-c72f343f25b9'):
        await page.wait_for_load_state('domcontentloaded', timeout=5000)
        await page.evaluate('window.scrollBy(0, 500)')
    
    async with testmu.step("Hover over 'the first iPhone product card in the Products meeting the search criteria grid, leftmost card'", instruction_id='927a3936-bdce-4cb1-bb0b-1272a60f0092'):
        coords = await testmu.get_vision_coordinates(page, "Hover over 'the first iPhone product card in the Products meeting the search criteria grid, leftmost card'", "click", 960, 540)
        await page.mouse.move(coords['x'], coords['y'])
        
    
    async with testmu.step('Clicking the iPhone product link in the first search result', instruction_id='ac574874-6ab8-48e3-911a-d6f8bffa99d7'):
        _loc_2 = page.locator("#mz-product-grid-image-40")
        
        await _loc_2.click()
    _condition_met = False
    _until_retries = 0
    while _until_retries < 10:
        print(f"[until-loop] iteration {_until_retries + 1}/10")
        async with testmu.step('Waiting for the iPhone product page to finish loading', instruction_id='6d821d35-07ba-4a40-b280-d280f702602b'):
            await page.wait_for_timeout(500)
        await page.wait_for_timeout(500)
        if await testmu.check_until_condition(page, 'the heading "iPhone" is visible'):
            _condition_met = True
            break
        _until_retries += 1
    set_var("__result__", {"condition_met": _condition_met, "retries": _until_retries + 1})
    
    async with testmu.step('Clicking add to cart for the first result', instruction_id='6ed9f4d4-18fc-476a-8bc7-8ba6b1fa95a4'):
        _loc_3 = page.locator("internal:role=button[name=\"Add to Cart\"i]")
        
        await _loc_3.click()
    
    async with testmu.step('Clicking the shopping cart link in the header top-right', instruction_id='c91fc6dd-35cb-48a5-9a86-d5ec1bfafbd3'):
        _loc_4 = page.locator("internal:role=link[name=\"\"i]")
        
        await _loc_4.click()
    _condition_met = False
    _until_retries = 0
    while _until_retries < 10:
        print(f"[until-loop] iteration {_until_retries + 1}/10")
        async with testmu.step('Waiting for the shopping cart to finish loading', instruction_id='6f4e1b2e-f2c6-4e4b-ab0f-14cdfaa22d82'):
            await page.wait_for_timeout(500)
        await page.wait_for_timeout(500)
        if await testmu.check_until_condition(page, 'the heading "Shopping Cart (10.00kg)" is visible'):
            _condition_met = True
            break
        _until_retries += 1
    set_var("__result__", {"condition_met": _condition_met, "retries": _until_retries + 1})
    
    async with testmu.step('Checking whether the {{product_name}} product is present in the cart'):
        set_var('cart_contains_product_name', await testmu.textual_analyzer(page, wrapped_js="(els) => {\n  const __m = {42: 0};\n  const el = (i) => els[__m[i]];\n  const __v = (el(42).querySelector('td.text-start a')?.textContent.trim() === '{{product_name}}');\n  return (typeof __v === 'boolean' ? String(__v) : __v);\n}", locators=['internal:role=row[name="iPhone iPhone - Model:"i]'], query='whether the {{product_name}} product is present in the shopping cart table', expected_value='true', needs_unit_conversion=False, operator='equals', transforms=[], condition='the cart contains {{product_name}}', variables={'product_name': var('{{product_name}}')}, reprobe=True))
    
    async with testmu.step('Reading the {{product_name}} quantity from the cart'):
        set_var('product_name_cart_quantity', await testmu.textual_analyzer(page, wrapped_js='(els) => {\n  const __m = {42: 0};\n  const el = (i) => els[__m[i]];\n  const __v = (el(42).querySelector(\'input[name="quantity"]\')?.value);\n  return (typeof __v === \'boolean\' ? String(__v) : __v);\n}', locators=['internal:role=row[name="iPhone iPhone - Model:"i]'], query='the quantity input value for the {{product_name}} row in the shopping cart table', expected_value='1', needs_unit_conversion=False, operator='equals', transforms=['strip'], condition='the quantity of {{product_name}} in the cart is 1', reprobe=True))
    
    async with testmu.step('Assertion check', instruction_id='35dd024e-64b0-411f-aafd-548b16206185'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'the cart contains {{product_name}}', 'passed': True, 'operator': 'equals', 'transforms': [], 'json_path': None, 'expected': 'true', 'extracted_value': '{{cart_contains_product_name}}', 'store_key': 'cart_contains_product_name', 'variable_refs': {'{{cart_contains_product_name}}': 'true', '{{product_name}}': 'iPhone'}}, {'description': 'the quantity of {{product_name}} in the cart is 1', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'json_path': None, 'expected': '1', 'extracted_value': '{{product_name_cart_quantity}}', 'store_key': 'product_name_cart_quantity', 'variable_refs': {'{{product_name_cart_quantity}}': '1', '{{product_name}}': 'iPhone'}}], 'sub_checks': [{'description': 'the cart contains {{product_name}}', 'store_key': 'cart_contains_product_name', 'expected_value': 'true', 'extracted_value': '{{cart_contains_product_name}}', 'operator': 'equals', 'transforms': []}, {'description': 'the quantity of {{product_name}} in the cart is 1', 'store_key': 'product_name_cart_quantity', 'expected_value': '1', 'extracted_value': '{{product_name_cart_quantity}}', 'operator': 'equals', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'the cart contains {{product_name}} with quantity 1'})


if __name__ == "__main__":
    testmu.run(test)