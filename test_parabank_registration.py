"""
================================================================================
GHERKIN SYNTAX INDONESIA / ENGLISH
================================================================================
Feature: Registrasi Pengguna Baru di ParaBank

  Scenario: Registrasi Berhasil dengan Data Valid (Positive Case)
    Given Pengguna berada di halaman registrasi ParaBank
    When Pengguna mengisi semua data formulir dengan valid dan username unik
    And Pengguna mengklik tombol "Register"
    Then Sistem menampilkan pesan sukses "Your account was created successfully."

  Scenario: Registrasi Gagal karena Password Kosong (Negative Case 1)
    Given Pengguna berada di halaman registrasi ParaBank
    When Pengguna mengisi semua data kecuali kolom password
    And Pengguna mengklik tombol "Register"
    Then Sistem menampilkan pesan error "Password is required."

  Scenario: Registrasi Gagal karena Konfirmasi Password Tidak Sesuai (Negative Case 2)
    Given Pengguna berada di halaman registrasi ParaBank
    When Pengguna mengisi password "SecurePass123" dan konfirmasi password "WrongPass123"
    And Pengguna mengklik tombol "Register"
    Then Sistem menampilkan pesan error "Passwords did not match."
================================================================================
"""

import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def driver():
    # Setup WebDriver automatically using webdriver-manager
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.implicitly_wait(5)
    
    # Go directly to the registration page
    driver.get("https://parabank.parasoft.com/parabank/register.htm")
    yield driver
    
    # Teardown
    driver.quit()

def test_positive_registration(driver):
    """Scenario: Registrasi Berhasil dengan Data Valid"""
    # Generate a unique username to avoid "This username already exists" error on repeated runs
    unique_username = f"user_dev_{int(time.time())}"
    
    driver.find_element(By.ID, "customer.firstName").send_keys("John")
    driver.find_element(By.ID, "customer.lastName").send_keys("Doe")
    driver.find_element(By.ID, "customer.address.street").send_keys("123 Main St")
    driver.find_element(By.ID, "customer.address.city").send_keys("Jakarta")
    driver.find_element(By.ID, "customer.address.state").send_keys("DKI")
    driver.find_element(By.ID, "customer.address.zipCode").send_keys("12345")
    driver.find_element(By.ID, "customer.phoneNumber").send_keys("08123456789")
    driver.find_element(By.ID, "customer.ssn").send_keys("999-99-9999")
    
    driver.find_element(By.ID, "customer.username").send_keys(unique_username)
    driver.find_element(By.ID, "customer.password").send_keys("Password123")
    driver.find_element(By.ID, "repeatedPassword").send_keys("Password123")
    
    driver.find_element(By.XPATH, "//input[@value='Register']").click()
    
    # Validation
    success_msg = driver.find_element(By.XPATH, "//p[contains(text(), 'created successfully')]").text
    assert "Your account was created successfully." in success_msg
    
    # Take screenshot of the success state
    driver.save_screenshot("screenshot_positive_success.png")

def test_negative_registration_missing_password(driver):
    """Scenario: Registrasi Gagal karena Password Kosong"""
    driver.find_element(By.ID, "customer.firstName").send_keys("Jane")
    driver.find_element(By.ID, "customer.lastName").send_keys("Doe")
    driver.find_element(By.ID, "customer.username").send_keys(f"jane_{int(time.time())}")
    
    # Leave password fields empty intentionally
    driver.find_element(By.XPATH, "//input[@value='Register']").click()
    
    # Validation
    error_msg = driver.find_element(By.ID, "customer.password.errors").text
    assert "Password is required." in error_msg
    
    driver.save_screenshot("screenshot_negative_missing_password.png")

def test_negative_registration_password_mismatch(driver):
    """Scenario: Registrasi Gagal karena Konfirmasi Password Tidak Sesuai"""
    driver.find_element(By.ID, "customer.firstName").send_keys("Alex")
    driver.find_element(By.ID, "customer.lastName").send_keys("Smith")
    driver.find_element(By.ID, "customer.username").send_keys(f"alex_{int(time.time())}")
    
    driver.find_element(By.ID, "customer.password").send_keys("Secure123")
    driver.find_element(By.ID, "repeatedPassword").send_keys("Mismatch123") # Different password
    
    driver.find_element(By.XPATH, "//input[@value='Register']").click()
    
    # Validation
    error_msg = driver.find_element(By.ID, "repeatedPassword.errors").text
    assert "Passwords did not match." in error_msg
    
    driver.save_screenshot("screenshot_negative_password_mismatch.png")