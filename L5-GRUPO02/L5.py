import sys

from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI 
from mn_wifi.net import Mininet_wifi

def topology():
    net = Mininet_wifi()
    
    
    #TODO ESTO ES APS
    info("*** Creating nodes\n")
    ap0 = net.addAccessPoint('ap0', ssid="ap0-ssid", channel="1", position='0,0,0')

    #APs a la izquierda
    ap1 = net.addAccessPoint('ap1', ssid="ap1-ssid", channel="4", position='-46,-37,0')
    ap2 = net.addAccessPoint('ap2', ssid="ap2-ssid", channel="5", position='-113,-35,0')
    ap3 = net.addAccessPoint('ap3', ssid="ap3-ssid", channel="6", position='-113, 35, 0')
    ap4 = net.addAccessPoint('ap4', ssid="ap4-ssid", channel="7", position='-46, 37, 0')
    
    #APs a la derecha
    ap5 = net.addAccessPoint('ap5', ssid="ap5-ssid", channel="9", position='61, -43, 0')
    ap6 = net.addAccessPoint('ap6', ssid="ap6-ssid", channel="10", position='130, 0, 0')
    ap7 = net.addAccessPoint('ap7', ssid="ap7-ssid", channel="11", position='61, 43, 0')
    
    
    
    #ESTACIONES
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', position='-50,0,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', position='-250,-15,0')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', position='-47,38,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', position='0,0,0')
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05', position='0,140,0')

    c1 = net.addController('c1')
    
    #NIVEL DE PÉRDIDA DE SEÑAL 3.7
    info("*** Configuring propagation model\n")
    net.setPropagationModel(model="logDistance", exp=3.7) # <-- Cambia 3.7 por tu valor
    
    
    info("*** Configuring nodes\n")
    net.configureNodes()
    
    
    info("*** Associating Stations\n")
    net.addLink(ap1, ap2)
    
    info("*** Rendering\n")
    net.plotGraph(min_x=-300, min_y=-300, max_x=300, max_y=300)
    info("*** Mobility initialization\n")
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='2,2,0')
    net.mobility(sta1, 'stop', time=10, position='10,2,0')
    net.stopMobility(time=10)
    
    info("*** Initialize network\n") 
    net.build() 
    c1.start() 
    ap1.start([c1]) 
    ap2.start([c1]) 
    

    info("*** Starting Mininet CLI\n") 
    CLI(net) 
    
    info("*** Closing\n") 
    net.stop()
    

if __name__ == '__main__':
    setLogLevel('info')
    topology() 
