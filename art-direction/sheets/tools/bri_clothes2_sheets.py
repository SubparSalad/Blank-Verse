"""Every Briska pose, drawn again in her fair-day clothes. python bri_clothes2_sheets.py [1|2|3]: 1 the first sheet with town, 2 and 3 her later fighting styles."""
import sys,sheet; from bri_clothes2 import BriskaFair; from bri_acts import BATTLE,ROWS; from bri_styles import STYLE2,STYLE3
if __name__=='__main__':
    sp=BriskaFair(); w=sys.argv[1:] or ['1','2','3']; nb=len(BATTLE); O='scratch/w/s3/out/'
    if '1' in w: sheet.make(sp,ROWS,O+'c2_1','Briska, fair-day clothes',groups=[('Briska in fair-day clothes, in battle',range(nb)),('Briska in fair-day clothes, in town',range(nb,len(ROWS)))])
    if '2' in w: sheet.make(sp,STYLE2,O+'c2_2','Briska, fair-day clothes, style 2',groups=[('Briska in fair-day clothes, style 2: trusting',range(len(STYLE2)))])
    if '3' in w: sheet.make(sp,STYLE3,O+'c2_3','Briska, fair-day clothes, style 3',groups=[('Briska in fair-day clothes, style 3: together',range(len(STYLE3)))])
