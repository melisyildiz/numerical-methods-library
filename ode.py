def euler_method(f, y0, t0, t_end, h):
    """
    Euler metodu ile diferansiyel denklem çözümü.
    
    Parametreler:
    f     : Türev fonksiyonu (dy/dt = f(t, y))
    y0    : y'nin başlangıç değeri (Initial condition)
    t0    : Başlangıç zamanı
    t_end : Bitiş zamanı
    h     : Adım büyüklüğü (Step size)
    
    Dönüş:
    t_values, y_values (Zaman ve hesaplanan y değerlerini içeren listeler)
    """
    t_values = [t0]
    y_values = [y0]
    
    t_current = t0
    y_current = y0
    
   
    while t_current < t_end:
        # Euler Formülü: y_{n+1} = y_n + h * f(t_n, y_n)
        y_next = y_current + h * f(t_current, y_current)
        t_next = t_current + h
        
      
        y_values.append(y_next)
        t_values.append(t_next)
        
    
        y_current = y_next
        t_current = t_next
        
    return t_values, y_values
def rk4_method(f, y0, t0, t_end, h):
    """
    4. Mertebeden Runge-Kutta (RK4) metodu ile diferansiyel denklem çözümü.
    
    Parametreler:
    f     : Türev fonksiyonu (dy/dt = f(t, y))
    y0    : y'nin başlangıç değeri (Initial condition)
    t0    : Başlangıç zamanı
    t_end : Bitiş zamanı
    h     : Adım büyüklüğü (Step size)
    
    Dönüş:
    t_values, y_values (Zaman ve hesaplanan y değerlerini içeren listeler)
    """
    t_values = [t0]
    y_values = [y0]
    
    t_current = t0
    y_current = y0
    
    while t_current < t_end:
       
        k1 = h * f(t_current, y_current)
        k2 = h * f(t_current + h/2, y_current + k1/2)
        k3 = h * f(t_current + h/2, y_current + k2/2)
        k4 = h * f(t_current + h, y_current + k3)
        
        
        y_next = y_current + (1/6) * (k1 + 2*k2 + 2*k3 + k4)
        t_next = t_current + h
        
        y_values.append(y_next)
        t_values.append(t_next)
        
        y_current = y_next
        t_current = t_next
        
    return t_values, y_values