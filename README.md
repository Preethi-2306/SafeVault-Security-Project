# SafeVault Security Project

## Project Title

Secure SafeVault Application with Authentication and Input Validation

## Overview

This project demonstrates secure coding practices including authentication, input validation, and protection against SQL Injection and XSS.

## Vulnerabilities Identified

* SQL Injection due to unsafe queries
* Cross-Site Scripting (XSS)
* Weak password storage

## Fixes Applied

* Used parameterized queries to prevent SQL Injection
* Implemented input validation
* Escaped user input to prevent XSS
* Used password hashing for secure authentication
* Implemented basic role-based access control (RBAC)

## Testing

* Verified SQL injection attacks are blocked
* Verified XSS inputs are sanitized
* Tested login and registration functionality

## Role of Copilot

Copilot assisted in generating secure code, suggesting fixes for vulnerabilities, and improving authentication and validation logic.
