def printAndLog(dirName,line):
    print(line)
    logFile = open(dirName+'/logFile.txt','a+')
    logFile.writelines(line+'\n')
    logFile.close()
    return

x = np.arange(xl, xr+delta, delta)
xint = (x[:-1]+x[1:])/2



# x22, y22 = np.meshgrid(x2,y2)
printAndLog(dirName, 'x: %d' % np.shape(xint))
printAndLog(dirName, 'x2: %d ' % np.shape(x))