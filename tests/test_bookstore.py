from playwright.sync_api import expect
import time

def test_bookstore(pages):
    page = pages
       
# navigate to bookstore button
    page.locator('#gotoStore').click(force=True)
    page.wait_for_timeout(5000)

    # search the book
        
    page.locator('#searchBox').fill("Learning JavaScript Design Patterns")
    page.wait_for_timeout(5000)

    page.locator('//*[@id="searchBox"] / following-sibling :: button').click()
    page.wait_for_timeout(5000)

    expect(page.locator("text=Learning JavaScript Design Patterns")).to_be_visible()
    page.wait_for_timeout(5000)

    page.locator('text=Learning JavaScript Design Patterns').click()
    page.wait_for_timeout(5000)

    titel = page.locator('#userName-value').nth(2).inner_text()
    author = page.locator('#userName-value').nth(4).inner_text()
    publisher = page.locator('#userName-value').nth(5).inner_text()

    with open("book_details.txt", "w") as file:
        file.write(f"Title: {titel}\n")
        file.write(f"Author: {author}\n")
        file.write(f"Publisher: {publisher}\n")

    print("Title: ", titel)
    print("Author: ", author)
    print("Publisher: ", publisher)
