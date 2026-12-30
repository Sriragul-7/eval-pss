# Pattudai App

Custom Frappe app for Pattudai Silks and Sarees (weaver production).

## Customization - 01 : Weaver Profile
Files: weaver_profile.py, weaver_profile.js
- Stops duplicate looms and counts looms
- Creates a warehouse for each weaver
- Shows suspension reason only when suspended

## Customization - 02 : Paavu Loom Assignment
Files: paavu_loom_assignment.py, paavu_loom_assignment.js, assignment_progress.py
- Checks paavu suits the loom and is in the weaver's warehouse
- Only one running paavu per loom
- Calculates remaining quantity and status
- Early closure saves the shortfall

## Customization - 03 : Receipt Hook
Files: subcontracting_receipt.py
- Submit adds sarees to the assignment, cancel takes them back
- Blocks receipts over the paavu capacity

## Customization - 04 : Paavu Replacement
Files: paavu_replacement.py
- Daily job forecasts when the paavu will finish
- Uses stock paavu or creates a draft Work Order

## Customization - 05 : Real Time Alert
Files: production_alerts.py, production_alerts.js
- Sends a popup to managers when the status changes

## Customization - 06 : Weekly Collection
Files: weekly_collection.py, weekly_collection.js
- Button on Supplier to enter sarees collected for each loom
- Creates a draft Subcontracting Receipt for each loom