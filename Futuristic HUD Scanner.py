import matplotlib.pyplot as plt
import numpy as np

plt.ion()
theta = np.linspace(0, 2*np.pi, 300)

for t in np.linspace(0, 10, 100):
    plt.clf()
    plt.gca().set_facecolor("black")
    
    # Desenha os círculos concêntricos do radar
    for r in [1, 1.5, 2]:
        plt.plot(r*np.cos(theta), r*np.sin(theta), 
                 color='cyan', alpha=0.3)
    
    angle = t
    x = [0, 2*np.cos(angle)]
    y = [0, 2*np.sin(angle)]
    
    # Desenha a linha varredora do radar
    plt.plot(x, y, color='lime', lw=2)
    
    # Desenha os pontos (alvos) orbitando
    for a in np.linspace(0, 2*np.pi, 6):
        px = 1.5*np.cos(a + t*0.5)
        py = 1.5*np.sin(a + t*0.5)
        plt.scatter(px, py, color='red', s=50)
        
    # Configurações de exibição e limites do gráfico
    plt.scatter(0, 0, color='cyan', s=100)
    plt.xlim(-2.5, 2.5)
    plt.ylim(-2.5, 2.5)
    plt.axis('off')
    plt.title("🛰️ Futuristic HUD Scanner", color='white')
    
    plt.pause(0.05)

plt.show()