# Changelog of Django CRM software

All notable changes to the [Django CRM project](https://github.com/DjangoCRM/django-crm) will be documented in this file.

_The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html)._

<!-- Types of changes: Added, Changed, Deprecated, Improved, Fixed, Removed, -->
<!-- ## Unreleased -->

## Unreleased

### Fixed

- Import PermissionDenied in create_email view by @kayaal34
- Preserve contact-form values as submitted; HTML escaping is handled when values are rendered, avoiding stored HTML entities in commercial requests.
- Reminder crash when the working day starts after ten to the hour by @monlex13
- Request source statistics page no longer fails when there are no requests in the last year
- Count payments made on the first day of the period in the "Income averaged over the year" chart
- Keep the bars of the "Conversion of primary requests" chart inside the chart: both conversion charts now share the higher of their two maximums

### Improved

- Improve security by fixing a template injection in the massmail signature preview by @arwangpopularr
- Escape contact/lead/company names in admin list HTML by @pablochiquis97

## [3.1.1] - 2026-10-17

### Added

- Show the company logo, if it has one, in the Contact info section of the deal page by @vaibhav8a
- Enforce view permission in download_original_email view by @kats1123
- Multilingual support for help URLs in help_url_data.py
- Currency and notes fields to country model and update admin interface
- view_country permission and update CountryAdmin list_filter

### Improved

- Search countries by the beginning of their phone code when the search contains only digits by @ect2000
- Scope DeleteDuplicateObject lookups to the department-filtered queryset @isazajuancarlos
- Enhance HTML safety and formatting in email handling
- Enforce permission checks for various admin actions

### Fixed

- Improve error handling in clean method of RequestForm and restore department if changed
- Fix user transfer crashing when a deal's stage or closing reason has no same-named counterpart in the new department by @ggranberry
- Scope reply_email to the permitted queryset and sanitize picture upload filename by @p-w

#### Full Changelog: [v3.1.0...v3.1.1](https://github.com/DjangoCRM/django-crm/compare/v3.1.0...v3.1.1)

## [3.1.0] - 2026-10-17

### Added

- The discount type and value fields to Deal model and update related logic
- Added support for different favicons for the CRM and Admin sites
- Enhance CRM functionality regarding countries
  - Added country regions: Continental, Sub and Intermediary
  - Added country codes:ISO 3166-1 alpha-2 code, Phone code
  - Added country flags to the country model and display them in the CRM interface
  - Added the ability to assign a user
- The 'no_reply_needed' field has been added to the CrmEmail model
- Add success message with company link after Lead conversion by @riddhikale
- Check view permissions in the print views by @choksi2212
- Add "Show counts" to the commercial requests list by @IdiotCoffee

### Fixed

- The `product_price_info` view returned a server error for a non-numeric product or deal currency id, returned the amount "NaN" for a quantity or discount of `NaN`, and returned a server error for `Infinity` on a product with no currency. It now answers with its usual JSON errors.
- Unit tests for the `product_price_info` view by @vaibhav8a (#526).
- Fix the `set_queryset` method for cases where an object is added by a superuser or super-operator.

### Changed

- Refactor pending status logic in RequestAdmin and extract to helper function
- Update discount type terminology from 'Fixed Price' to 'Fixed Value' in Deal model and related documentation
- To avoid the limitation on the length of the "Request-URI" when performing the "Change owner of selected Companies" action
  on a large set of companies, the method for transmitting selected company IDs has been changed by @mmaxjr

#### Full Changelog: [v3.0.2...v3.1.0](https://github.com/DjangoCRM/django-crm/compare/v3.0.2...v3.1.0)

## [3.0.2] - 2026-09-26

### Fixed

- Fix mass mailing creation form display by @IdiotCoffee
- Add department to price tier creation and improve warning messages
- Fix the logic for adding a price tier in ProductAdmin.change_view()

## [3.0.1] - 2026-09-16

### Fixed

- Change innerHTML to innerText for safer text assignment in outputinline.js
- Fix get_form to check for tier_name in base_fields before accessing price rules
- Fix: Ensure currency is set from deal in clean_fields and save methods

## [3.0.0] - 2026-09-13

### Added

- Pricing framework added: Defining rules at the department and product category levels,
  creating product price tiers, recalculating the total value of products in a deal based
  on the price tier and deal currency, exporting the price list to an Excel file.
- Add optional UTM and ad click ID fields to Requests and contact forms by @Atroci 
- Add CRM email notifications toggle and respect it in outgoing emails
- Getting a queryset using a filter by department for superusers in Request Change View
- Added the ability to add a main image to products by @mo-hossam-stack
- Add display of the CC field (if not empty) for incoming inline emails by @PozziTiv4ik
- Add "Late response" TransactionQualitySignal
- Added a copy email account button by @oiahoon
- Add display of company logos (if any) along with their names to the contact list page by @w3lld1
- Added unit tests for file upload view by @sarkarshrayan2-max

### Improved

- Enhance email import logic: Add CRM_HOST setting and update received_from_crm function to 
  check for CRM_HOST in addition to CRM_IP to avoid accidentally importing emails sent from CRM.
- Hide attachment icon on TransactionQualityEvent inlines when no files exist by @mo-hossam-stack
- Escape inquiry e-mail subject in CRM admin change-list. By @tonghuaroot
- Restrict the scope of `message_preview` to the user's department by @dizconnectz
- Hide Create Deal button for duplicate or case requests by @muralisanjith
- Add copying of the website address from the Request to a new Lead by @snowyukitty

### Changed

- The Output.currency field is no longer available to the user. The value of Deal.currency is stored in it
- Refactor image resizing logic to adjust dimensions based on aspect ratio conditions
- On the Request and Deal Edit pages, change the inline email edit button (pencil icon) so
  that clicking it opens the email edit page in a new tab (not pop-up) by @Sowaiba-01

### Fixed

- TheFile.__str__ to always return the filename by krsahil8825
- Add Company relationship to Request during Lead conversion by @surajthedev
- Fix Installation Doc by @picklesin

#### Full Changelog: [v2.4.0...v3.0.0](https://github.com/DjangoCRM/django-crm/compare/v2.4.0...v3.0.0)

## [2.4.0] - 2026-05-16

### Added

- Added the ability to add logos to companies
- Added display of company names in lists with thumbnails of their logos or icons
- Added the ability to add avatars/photos to leads and contacts
- Added display of names of leads and contacts in lists with thumbnails of their avatars/photos or an icon

### Fixed

- Fixed weight field change handling
- Fixed PermissionError occurring when tests access MonthlySnapshotSaving simultaneously

### Improved

- Refactor contact admin field layout for improved readability

### Changed

- Moved the resize image functionality to common utils

#### Full Changelog: [v2.3.1...v2.4.0](https://github.com/DjangoCRM/django-crm/compare/v2.3.1...v2.4.0)

## [2.3.1] - 2026-04-26

### Fixed

- Fixed getting recipient options in user profile chat
- Fixed translation key for 'Date' in view_snapshots.html

### Improved

- Enhanced TaskAdmin: update field ordering and add custom form for task widget

### Changed

- Refactor owner lookups to use User model directly instead of USER_MODEL in outputstatadmin.py

#### Full Changelog: [v2.3.0...v2.3.1](https://github.com/DjangoCRM/django-crm/compare/v2.3.0...v2.3.1)

## [2.3.0] - 2026-04-19

### Added

- Added user avatars to the lookups in:
  - owner filters
  - responsible filters
  - memo recipient filter ("to")
- Added filter by owner for payments to use user avatars
- Refactor responsible and subscribers list methods to add thumbnails to usernames
- Refactor person method to add thumbnails to usernames for owner and co-owner
- Added validation for product specification in RequestForm
- Created ByDepartmentFilter for UserProfileAdmin
- Added pillow library to requirements
- New ua translations

### Improved

- Improved request counter logic for users who combine the Sales Manager role with other roles

### Fixed

- Fixed owner filter logic in memos for users with the "Chief" role.
- Fix permission check for file uploads in memos before review
- Fix product specification warning in RequestAdmin

#### Full Changelog: [v2.2.0...v2.3.0](https://github.com/DjangoCRM/django-crm/compare/v2.2.0...v2.3.0)

## [2.2.0] - 2026-04-05

### Added

- Add the following feature to the user's profile page:
  - to upload an avatar with automatic resizing and a circular mask
  - to change CRM interface language

### Improved

- Enhance ProductAdmin: Add handling and improve list display with clickable category and type links.
- Improve the filtering logic of the Deal model by closing reason or stage.

### Changed

- Refactor TYPE_CHOICES in Product model from tuple to dictionary

#### Full Changelog: [v2.1.0...v2.2.0](https://github.com/DjangoCRM/django-crm/compare/v2.1.0...v2.2.0)

## [2.1.0] - 2026-03-15

### Added

- Ability to add files to TransactionQualityEventInline
- The ability to view and download files attached to TransactionQualityEvent on Deals page by @HaimLee-4869 in #404
- URL of help page for Email in CRM list page
- URL of help page for Email Account list page
- TransactionQualityEvent class for better handling of transaction quality events and related files
- New uk translations

### Improved

- TransactionQualityEventI objects
- Refactor stqs method in DealAdmin to simplify total calculation and URL generation
- Refactor EmailAccountAdmin field titles and enhance main_account display method
- Refactor MonthlySnapshotSaving logic and imports
- Enhance EmailAccountAdmin with additional display methods and improve field descriptions

#### Full Changelog: [v2.0.1...v2.1.0](https://github.com/DjangoCRM/django-crm/compare/v2.0.1...v2.1.0)

## [2.0.1] - 2026-02-22

### Fixed

- Fixed a bug that occurred in the get_fields method when attempting to open a user profile.

### Added

- Added unit tests for the reload_field view by @omorros
- Added a "default" column to the signature selection page

#### Full Changelog: [v2.0.0...v2.0.1](https://github.com/DjangoCRM/django-crm/compare/v2.0.0...v2.0.1)

## [2.0.0] - 2026-01-08

### Added

- Compatibility with Django 6
- Monitoring functionality of the Composite Transaction‑Quality Score (CTQS)
- Integration with the web help center:
  - Configure the choice between using external help pages and built-in help (deprecated).
  - Mapping external help URLs to CRM Pages.
- Name prefix setting for parsing full names.
- Control over the user's `is_active` field in UserProfileAdmin for superusers.
- SALES MANAGER user creation to setupdata command
- Query string to delete duplicates URL by @tibisabau
- Automatically adds the name of the deleted duplicate city to the list of alternative names of
  the original city instance by @DARK-1926.
- Unit tests for the get_search_results method of LogEntrytAdmin class by @adityashirsatrao007
- Unit tests for the ByVIPStatus filter by @mariami57
- Unit tests for the City model and CityAdmin functionality @tibisabau

### Improved

- Conversion results report revised by @tibisabau.
- Enhance full name parsing with configurable name prefixes.
- The `get_help_url` function for obtaining the help url with a single database query.
- Fixed loss of query string when redirecting after deleting a duplicate object by @Sonu64.
- The change_list template for payments to be compatible with Django 6.

### Fixed

- Fixed loss of query string when redirecting after deleting a duplicate object by @Sonu64.
- Fixed the exclusion of the task executor from its subscribers.
- Fixed for PostgreSQL:
  - add exception handling for ProgrammingError in SendMassmail
  - test of chat

### Changed

- In the list of deals, the marking of irrelevant transactions has been changed.
- Refactor save_to_excel function to use keyword arguments for avoid Panda's FutureWarning

#### Full Changelog: [v1.7.0...v2.0.0](https://github.com/DjangoCRM/django-crm/compare/v1.7.0...v2.0.0)

## [1.7.0] - 2025-12-13

### Added

- Handling for recipients who did not receive mailings in newsletters subscriptions.
- VIP status filter to enhance recipient filtering options (Company, Contact, Lead).
- Remove VIP status action to Company, Contact, and Lead.
- Warning when creating an email about a deal involving a partner.

### Improved

- Hide the unused "+ Add" button for User profile on the CRM home pages by @Daksh2000.
- Hide the unused "+ Add" button for Mailing Outs on the CRM home pages by @jroneel.
- The task reminder test

#### Full Changelog: [v1.6.1...v1.7.0](https://github.com/DjangoCRM/django-crm/compare/v1.6.1...v1.7.0)

## [1.6.1] - 2025-10-31

### Fixed

- Fixed dependency conflict - rolled back maxminddb to version 2.8.2.

### Improve

- Eliminate duplicate requests and cases from analytical reports

#### Full Changelog: [v1.6.0...v1.6.1](https://github.com/DjangoCRM/django-crm/compare/v1.6.0...v1.6.1)

## [1.6.0] - 2025-10-18

### Added

- Added SQLite3 option, which makes it easier to run and try out CRM locally, without installing a database by @alanmehio.  
  **Important!** SQLite3 is not suitable for regular CRM operation.
- An automatic redirect (AdminRedirectMiddleware) has been implemented from the administrators' website
  to the CRM website for users who do not have superuser status. 
- Functionality for working with cases (incidents) has been added to the CRM:
  - Added the `case` field:
    - to the Request model by @iclectic in #273
    - to the `RequestAdmin` by @souhil25 in #278
  - Cases are excluded from deal creation by @Tosinibikunle
  - Cases processing logic: including closure and reactivation actions

- Added the fields `region` ("Region/State") and `district` ("District/County"):
  - to the models Company, Contact and Lead by @Tosinibikunle in #262
  - to the `CompanyAdmin` by @summer1220 in #265
  - to the `LeadAdmin` by @Faria-Shahid in #276
  - to the `ContactAdmin` by @ritkaarsingh30 in #281
  - Fields added to lead conversion by @Tosinibikunle

### Improve

- Improve the visual representation of the sales funnel in CRM Analytics by @Sohamactive.
- Hide `duplicate` and `case` fields (checkboxes) on a change page of Request
  if Deal was created (`if obj.deal`) by @MULTidll.

### Fixed

- Handle the exception `django.db.utils.OperationalError: no such table: settings_massmailsettings`
  that occurs when running the `python manage.py setupdata` command (during project installation) by @MULTidll.
- Fixed several conflicts between the roles boss and sales manager in case these roles are assigned to the same user.

### Removed

- Remove the unused "+ Add" button for deals on the CRM homepage by @MULTidll.

#### Full Changelog: [v1.5.2...v1.6.0](https://github.com/DjangoCRM/django-crm/compare/v1.5.2...v1.6.0)

## [1.5.2] - 2025-08-16

### Added

- Added icon marking for Requests that do not specify products.
- When saving a Deal with specified Products, adding products to the Request has been added if none are specified in it.
- Added the responsible user to the subject of the task/project closure email notification.
- New translations.

### Improve

- Visualization of the Sales Funnel report.
- Improved 'Correspondence' button title.

### Removed

- Unused 'View on site' button in change forms of Request, Lead, Shipment.

#### Full Changelog: [v1.5.1...v1.5.2](https://github.com/DjangoCRM/django-crm/compare/v1.5.1...v1.5.2)

## [1.5.1] - 2025-07-27

### Fixed

- Fixed rendering of change list pages for mailings and messages if the HTML code of some messages contains errors.

### Improve

- LogEntrytAdmin:
  - improve search functionality
  - add `action_time` to `list_display`

### Added

- Add error handling to `message_preview` view

### Changed

- Set X_FRAME_OPTIONS to SAMEORIGIN for allow massmail message preview in iframe.

#### Full Changelog: [v1.5.0...v1.5.1](https://github.com/DjangoCRM/django-crm/compare/v1.5.0...v1.5.1)

## [1.5.0] - 2025-07-12

### Added

- Added visualization of mailing messages:
  - on the list page of these messages
  - on mailing list page
- The site for administrators has been expanded to provide access to logs of user actions on CRM objects.
  In addition to searching and filtering by many parameters, this allows administrators to see the history of
  all objects, including deleted ones.
- Added the URL of the page "you have unsubscribed successfully" to the context of the preview of messages for the mailing.
- The ability to rewrite the date and time format for a more compact data presentation.  
  This can be done in the `webcrm/datetime_settings.py` file.
- Added functionality to exclude recipients from created mailing.
- New translations.

### Fixed

- Added a delay to ensure Django starts before executing massmail and avoid a RuntimeWarning.
- Added distinct() to `get_queryset` in MemoAdmin to eliminate duplicate results.

#### Full Changelog: [v1.4.0...v1.5.0](https://github.com/DjangoCRM/django-crm/compare/v1.4.0...v1.5.0)

## [1.4.0] - 2025-06-21

### Added

- The ability to create a new commercial request based on an existing one.
- An icon has been added to the memos on the list page, displaying the presence of new messages in  
  the memos chat and the ability to immediately go to the selected chat.
- Dynamic tooltip for task sorting toggle.
- The number of Request fields available for modification via the administrators' site has been expanded.
- Validation for mailing status and dynamic user hints.
- Flag for mass mailing only during business hours.
- Search field on the email accounts list page.
- Expand newsletter mailing documentation with detailed usage instructions.

### Changed

- To improve the performance of the CRM and reduce peak RAM consumption,  
  annotation is now performed not on the entire queryset, but only on the objects of the current changelist page.
- Moved Massmail settings from settings.py to Admin web UI by @Ishubhammohole in #229  
  (**Update your settings:** `(ADMIN site) Home > Settings > Massmail Settings`).

#### Full Changelog: [v1.3.1...v1.4.0](https://github.com/DjangoCRM/django-crm/compare/v1.3.1...v1.4.0)

## [1.3.1] - 2025-05-23

### Changed

- Removed Skype Support from the CRM software as it is no longer supported by Microsoft.
- Enhance currency rate backend error handling and update tests accordingly.
- Refactor currency rate backend tests for clarity and efficiency
- Changed the company query counter to not show dashes if the value is missing

### Added

- Add scrollable wrapper for long mailing error notifications by @MULTidll in #217
- Add dynamic tooltip for deal sorting toggle

### Fixed

- Fix some translations

#### Full Changelog: [v1.3.0...v1.3.1](https://github.com/DjangoCRM/django-crm/compare/v1.3.0...v1.3.1)

## [1.3.0] - 2025-05-11

### Added

- Compatibility with Django 5.2.1 (LTS - long-term support release)
- Matching of a company in the database by the contents of the alternative names field.
- Action menu to remove stop phrases that are no longer used.
- Visual marking of duplicate commercial requests.
- Translations of CRM software into the following languages:
  - Romanian
  - Hebrew
- Warning message “Specify products” if a Request is saved without specifying products.

### Improve

- The algorithm for creating mailings has been simplified.
- Setting the reminder time check interval is now available through the admin site instead of using a settings file.
- Improve the test of the current backend for loading currency rates.

### Fixed

- Some minor fixes

#### Full Changelog: [v1.2.2...v1.3.0](https://github.com/DjangoCRM/django-crm/compare/v1.2.2...v1.3.0)

## [1.2.2] - 2025-03-22

### Added

- Added installation and configuration guide in Spanish

### Improved

- Improved help text in the `Reminder` model

### Fixed

- Removed duplicate notification texts
- Fixed Portuguese translation
- Fixed Vietnamese translation
- Fixed Turkish translation
- Fixed Nederlands translation
- Fixed Polish translation

#### Full Changelog: [v1.2.1...v1.2.2](https://github.com/DjangoCRM/django-crm/compare/v1.2.1...v1.2.2)

## [1.2.1] - 2025-03-01

### Fixed

- Fixed display of help page in English if it is not available in the current language.
- Fixed translations of CRM software## Unreleased
  - Spanish
  - German
  - French
  - Hindi
  - Chinese

### Added

Django-CRM user guide in Spanish

#### Full Changelog: [v1.2.0...v1.2.1](https://github.com/DjangoCRM/django-crm/compare/v1.2.0...v1.2.1)

## [1.2.0] - 2025-02-21

### Added

- Translations of CRM software into the following languages:
  - Hindi
  - Turkish
  - Polish
  - Arabic
  - Chinese
  - Japanese
  - Korean
  - Czech
  - Vietnamese
  - Greek
  - Indonesian

- ["Task-board & road map"](https://github.com/users/DjangoCRM/projects/1/views/1) project

### Fixed

- Correct the arguments of the filter for payments received in the previous period.
- Fix some typos in text messages.

#### Full Changelog: [v1.1.0...v1.2.0](https://github.com/DjangoCRM/django-crm/compare/v1.1.0...v1.2.0)

## [1.1.0] - 2025-01-25

### Added

Translations of CRM software into the following languages:

- Brazilian Portuguese
- Dutch
- French
- German
- Italian (by @anselmix80)
- Russian
- Spanish
- Ukrainian

### Improve

- `settings.py` to ensure stable execution of tests when language settings are overridden

### Fixed

- Test for receiving email notifications about subtask completion (#134)

#### Full Changelog: [v1.0.0...v1.1.0](https://github.com/DjangoCRM/django-crm/compare/v1.0.0...v1.1.0)

## [1.0.0] - 2025-01-11

### Added

- The ability to exclude some currencies from auto-update
- Recipient/sender names in CRM workflow messages and system notifications about sending/receiving emails.
- Draft field for Memo `fieldsets` in admin
- Allow the current user to be assigned to memo
- The ability to search for a company by its alternative name

### Fixed

- translation of the Email receipt notification.
- exception caused by chat in user profile.

### Changed

- The "add reminder" button on the main page has been removed.
- The display of the "massmail" field in the "Company," "Contact" and "Lead" models has been changed depending on its value.

#### Full Changelog: [v0.99...v1.0](https://github.com/DjangoCRM/django-crm/compare/v0.93...v1.0.0)

## [0.93] - 2024-10-20

### Added

- Visualization of the counterparty (Lead, Company, Company Contact) status as a recipient of newsletters:
  'subscribed' / 'unsubscribed'
- A filter by a custom date range has been added to the Payments, Shipments and Sales Report views
- The `get_crm_url` method to `BaseContact` model
- A detailed guide on how to update Django CRM software
- The 'disqualified' and 'massmail' fields to the counterparty models as well as to the export settings
- New public email domains to database (fixture)
- The filtering logic to exclude disqualified massmail recipients. Introduced new warning and error messages for
  handling excluded recipients and cases where no valid recipients remain.


### Changed

- Visualization of the status (pending / processed) of a commercial request in the Requests view
- The verbose name of the "owner" field of the Lead, Company, Company Contact models from "Owner" to "Assigned to"
- The logic for adding a tag filter in CRM application views
- The URL method from `get_absolute_url` to `get_crm_url` to correctly generate the counterparty's link in the CRM interface
- The tag `fieldsets` in Deal change view
- Bump requirements

### Improve

- Request owner change logic to check if the owner is part of the sales managers group before updating
  related objects (Lead, Company, Company Contact)
- The unsubscribe function to handle cases where the recipient does not exist.

### Fixed

- Fix for creating email notification subject for office memo received
- Fix `queryset` method of TagFilter class

### Full Changelog: [v0.92...v0.93](https://github.com/DjangoCRM/django-crm/compare/v0.92...v0.93)

## [0.92] - 2024-09-22

### Added

#### Translation

- Personal messages to non-current users are translated into the language specified in their profile
- Messages available to a user group are translated into the default language if at least one member of the group has chosen a language different from other members of the group

### Changed

- The algorithm for translating CRM system messages

### Full Changelog: [v0.91...v0.92](https://github.com/DjangoCRM/django-crm/compare/v0.91...v0.92)

## [0.91] - 2024-07-30

### Full Changelog: [v0.90...v0.91](https://github.com/DjangoCRM/django-crm/compare/v0.90...v0.91)

## [0.90] - 2024-07-21

### Initial public release
