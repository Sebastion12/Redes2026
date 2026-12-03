import sys

from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI 
from mn_wifi.net import Mininet_wifi

def topology():
    net = Mininet_wifi()
    
    
    #TODO ESTO ES APS
    info("*** Creating nodes\n")
    ap0 = net.addAccessPoint('ap0', ssid="ap0-ssid", channel="1", position='0,0,0', stp=True, failMode='standalone')

    #APs a la izquierda
    ap1 = net.addAccessPoint('ap1', ssid="ap1-ssid", channel="6", position='-46,-37,0', stp=True, failMode='standalone')
    ap2 = net.addAccessPoint('ap2', ssid="ap2-ssid", channel="6", position='-113,-35,0', stp=True, failMode='standalone')
    ap3 = net.addAccessPoint('ap3', ssid="ap3-ssid", channel="11", position='-113, 35, 0', stp=True, failMode='standalone')
    ap4 = net.addAccessPoint('ap4', ssid="ap4-ssid", channel="11", position='-46, 37, 0', stp=True, failMode='standalone')
    
    #APs a la derecha
    ap5 = net.addAccessPoint('ap5', ssid="ap5-ssid", channel="5", position='61, -43, 0', stp=True, failMode='standalone')
    ap6 = net.addAccessPoint('ap6', ssid="ap6-ssid", channel="6", position='130, 0, 0', stp=True, failMode='standalone')
    ap7 = net.addAccessPoint('ap7', ssid="ap7-ssid", channel="10", position='61, 43, 0', stp=True, failMode='standalone')
    
    
    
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
    
    
    # ASOCIACIONES DE NODOS
    info("*** Associating Stations\n")
    net.addLink(ap0, ap1)
    net.addLink(ap1, ap2)
    net.addLink(ap2, ap3)
    net.addLink(ap3, ap4)
    net.addLink(ap4, ap0)
    
    net.addLink(ap0, ap5)
    net.addLink(ap5, ap6)
    net.addLink(ap6, ap7)
    net.addLink(ap7, ap0)


    
    
    info("*** Rendering\n")
    net.plotGraph(min_x=-300, min_y=-300, max_x=300, max_y=300)
    
    
    
    
    #MOVILIDAD DE LOS NODOS
    info("*** Mobility initialization\n")
    net.startMobility(time=0)
    net.mobility(sta2, 'start', time=20, position='-250,-15,0')
    net.mobility(sta2, 'stop', time=60, position='250,-15,0')
    
    net.mobility(sta3, 'start', time=20, position='-47,38,0')
    net.mobility(sta3, 'stop', time=65, position='61,-43,0')
    
    net.mobility(sta4, 'start', time=20, position='0,0,0')
    net.mobility(sta4, 'stop', time=40, position='80,0,0')
    
    net.mobility(sta5, 'start', time=20, position='0,140,0')
    net.mobility(sta5, 'stop', time=90, position='0,-140,0')
    net.stopMobility(time=90)
    
    info("*** Initialize network\n") 
    net.build() 
    c1.start()
    ap0.start([c1]) 
    ap1.start([c1]) 
    ap2.start([c1]) 
    ap3.start([c1]) 
    ap4.start([c1]) 
    ap5.start([c1]) 
    ap6.start([c1]) 
    ap7.start([c1]) 



    

    info("*** Starting Mininet CLI\n") 
    CLI(net) 
    
    info("*** Closing\n") 
    net.stop()
    

if __name__ == '__main__':
    setLogLevel('info')
    topology() 
