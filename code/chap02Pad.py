import sys
import thinkstats2
import thinkplot

def main(script):
    hist = thinkstats2.Hist([1,2,2,3,5])
    print(hist.Freq(2))
    for val in sorted(hist.Values()):
        print(val, hist[val])
    #for val, item in hist.Items():
    #    print(val, item)
    thinkplot.Hist(hist)
    thinkplot.Show(xlabel = 'value', ylabel = 'frequency')

if __name__ == '__main__':
    main(*sys.argv)
