"""Offline service desk simulation. No accounts, services, directory APIs or device data."""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
RIGHTS = {
    'Coordinator': frozenset(('Read bookings', 'Add cases')),
    'Analyst': frozenset(('Read masked cases', 'Read totals')),
}
EMPTY = frozenset()


def route(ticket):
    if ticket['Source'] not in ('AD','Cloud') or ticket['Effective'] not in ('Now','Later'):
        return 'Manual review'
    if ticket['Action'] not in ('Join','Move','Leave'):
        return 'Manual review'
    if ticket['Approved'] != 'Yes':
        return 'Hold approval'
    if ticket['Action']=='Join':
        if ticket['Identity']!='New':
            return 'Check duplicate'
    elif ticket['Identity']!='Exists':
        return 'Verify identity'
    if ticket['Effective']=='Later':
        return 'Schedule'
    if ticket['Action']=='Leave':
        if ticket['Source']=='AD':
            return 'Contain with AD owner'
        return 'Contain and transfer' if ticket['Retention']=='Ready' else 'Contain and retain'
    if ticket['Role'] not in RIGHTS:
        return 'Escalate privilege'
    if ticket['Source']=='AD':
        return 'Route to AD owner'
    if ticket['UsageLocation']!='AU':
        return 'Confirm location'
    if ticket['Seat']!='Yes':
        return 'Request licence'
    return 'Plan starter' if ticket['Action']=='Join' else 'Replace access'


def apply_lab(ticket, current):
    disposition = route(ticket)
    if disposition in ('Plan starter','Replace access'):
        return RIGHTS[ticket['Role']]
    if disposition in ('Contain and retain','Contain and transfer'):
        return EMPTY
    return current


def main():
    with (ROOT/'requests.csv').open(newline='') as f:
        requests = list(csv.DictReader(f))
    items = {r['Ticket']:r for r in requests}
    if len(items)!=20 or len(requests)!=len(items):
        raise ValueError('Expected 20 unique tickets')
    rows = []

    def verify(key, expected, actual):
        if expected != actual:
            raise ValueError(f'{key} expected {expected}, got {actual}')
        rows.append([key,expected,actual,'PASS'])

    for key, ticket in items.items():
        verify(key,ticket['Expected'],route(ticket))
    start=apply_lab(items['J01'],EMPTY)
    moved=apply_lab(items['M01'],start)
    departed=apply_lab(items['L01'],start)
    verify('A01 authorised booking task',True,'Read bookings' in start)
    verify('A02 starter cannot read totals',False,'Read totals' in start)
    verify('A03 mover can read totals',True,'Read totals' in moved)
    verify('A04 old access removed',True,start.isdisjoint(moved))
    verify('A05 detect accidental union',True,(moved|start)!=RIGHTS['Analyst'])
    verify('A06 unapproved move leaves access unchanged',True,apply_lab(items['M04'],start)==start)
    verify('A07 no premature lockout',True,apply_lab(items['L02'],start)==start)
    verify('A08 block lab access despite pending retention',0,len(departed))
    verify('A09 no privileged grant',0,len(apply_lab(items['J07'],EMPTY)))
    verify('A10 missing seat holds the starter',0,len(apply_lab(items['J05'],EMPTY)))
    verify('A11 duplicate starter held',0,len(apply_lab(items['J03'],EMPTY)))
    verify('A12 no cloud write for an AD change',True,apply_lab(items['M03'],start)==start)
    verify('A13 repeat departure stays contained',0,len(apply_lab(items['L01'],departed)))
    verify('A14 no deletion decision',False,any('delete' in route(r).lower() for r in requests))
    with (ROOT/'results.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['Case','Expected','Observed','Result'])
        out.writerows(rows)
    print(len(rows),'offline checks passed')


if __name__=='__main__':
    main()
